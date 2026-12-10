#!/usr/bin/env python3
"""Pack and unpack the zip of the demo site (data/content), and hash a file.

    content-zip.py pack SRC_DIR OUT_ZIP    write a reproducible zip of the files under SRC_DIR
    content-zip.py unpack ZIP DEST_DIR     check a zip and replace the contents of DEST_DIR with it
    content-zip.py sha256 FILE             print the sha256 of FILE

pack is reproducible: the entries are sorted by name, carry a fixed time, fixed permissions and no
extra fields, and are deflated at level 9, so the same files give the same zip. The deflate output
can differ between zlib builds (another operating system or another Python), so compare hashes
of zips made on one machine; the hash a user pins is the hash of the zip that was published.

unpack is for a zip that came from the network (bin/setup-content.sh checks its sha256 first, this
checks what is inside): it refuses absolute or parent-relative names, unusual characters,
links and other special files, encrypted or duplicate entries, and more entries or bytes than a
generous limit, and it needs index.html. The files are extracted into a staging directory next to
DEST_DIR and moved into place only when all of them were read without an error. DEST_DIR itself is
kept (it is bind-mounted into the content container); what it held before is removed.

Standard library only. Run it with `python3 -I`.
"""
import hashlib
import os
import re
import shutil
import stat
import sys
import tempfile
import zipfile
from pathlib import Path

ZIP_DATE = (1980, 1, 1, 0, 0, 0)  # the earliest time a zip can store
FILE_MODE = (stat.S_IFREG | 0o644) << 16
MAX_ENTRIES = 20000  # the demo has about 2,800 files
MAX_BYTES = 500 * 1000 * 1000  # uncompressed, about 14 MB for the demo
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*$")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def pack(src_dir, out_zip):
    src = Path(src_dir)
    names = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())
    if not names:
        raise SystemExit(f"ERROR: {src} holds no files")
    out = Path(out_zip)
    out.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out.parent, prefix=out.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f, zipfile.ZipFile(f, "w") as zf:
            for name in names:
                info = zipfile.ZipInfo(name, ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3  # Unix, whatever the host is
                info.external_attr = FILE_MODE
                zf.writestr(info, (src / name).read_bytes(), zipfile.ZIP_DEFLATED, 9)
        os.chmod(tmp, 0o644)  # mkstemp makes it 0600
        os.replace(tmp, out)
    except BaseException:
        os.unlink(tmp)
        raise
    print(f"{out}\n  files   {len(names)}\n  size    {out.stat().st_size} bytes\n  sha256  {sha256_file(out)}")


def check_entries(zf):
    infos = zf.infolist()
    if len(infos) > MAX_ENTRIES:
        raise SystemExit(f"ERROR: the zip has {len(infos)} entries (limit {MAX_ENTRIES})")
    seen, total, files = set(), 0, []
    for info in infos:
        name = info.filename
        if info.is_dir():
            if not name.endswith("/") or not NAME_RE.match(name[:-1]):
                raise SystemExit(f"ERROR: unsafe directory name in the zip: {name!r}")
            continue
        if not NAME_RE.match(name) or ".." in name.split("/"):
            raise SystemExit(f"ERROR: unsafe file name in the zip: {name!r}")
        mode = info.external_attr >> 16
        if mode and not stat.S_ISREG(mode):
            raise SystemExit(f"ERROR: {name!r} is not a regular file (a link or another special file)")
        if info.flag_bits & 0x1:
            raise SystemExit(f"ERROR: {name!r} is encrypted")
        key = name.casefold()
        if key in seen:
            raise SystemExit(f"ERROR: duplicate entry {name!r}")
        seen.add(key)
        total += info.file_size
        if total > MAX_BYTES:
            raise SystemExit(f"ERROR: the zip unpacks to more than {MAX_BYTES} bytes")
        files.append(info)
    if "index.html" not in {i.filename for i in files}:
        raise SystemExit("ERROR: the zip has no index.html at its root (is it the site zip of this demo?)")
    return files


def unpack(zip_path, dest_dir):
    dest = Path(dest_dir).resolve()
    staging = dest.parent / (dest.name + ".staging")
    shutil.rmtree(staging, ignore_errors=True)
    staging.mkdir(parents=True)
    try:
        with zipfile.ZipFile(zip_path) as zf:
            files = check_entries(zf)
            written = 0
            for info in files:
                target = staging / info.filename
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(info) as src, open(target, "wb") as out:
                    data = src.read(info.file_size + 1)  # a zip that lies about its size is cut off here
                    if len(data) != info.file_size:
                        raise SystemExit(f"ERROR: {info.filename!r} is not the size the zip declares")
                    out.write(data)
                written += 1
        dest.mkdir(parents=True, exist_ok=True)
        for old in dest.iterdir():
            shutil.rmtree(old) if old.is_dir() and not old.is_symlink() else old.unlink()
        for new in staging.iterdir():
            shutil.move(str(new), str(dest / new.name))
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    print(f"Unpacked {written} files into {dest}")


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "pack":
        pack(args[1], args[2])
    elif len(args) == 3 and args[0] == "unpack":
        unpack(args[1], args[2])
    elif len(args) == 2 and args[0] == "sha256":
        print(sha256_file(args[1]))
    else:
        print(__doc__, file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except (zipfile.BadZipFile, OSError) as e:
        sys.exit(f"ERROR: {e}")
