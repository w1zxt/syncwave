import hashlib,os,shutil,tempfile
from pathlib import Path

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def safe_target(root,relative):
    target=root/relative
    for p in (target,*target.parents):
        if p==root.parent: break
        if p.is_symlink(): raise ValueError('Symlink in destination')
    return target

def sync(source,dest,apply=False,overwrite=False):
    source=Path(source).resolve(strict=True)
    raw_dest=Path(dest).absolute()
    if any(p.is_symlink() for p in (raw_dest,*raw_dest.parents)):
        raise ValueError('Symlink destination')
    dest=raw_dest.resolve()
    if not source.is_dir() or source==dest or source in dest.parents or dest in source.parents:
        raise ValueError('Choose disjoint folders')
    results=[]
    for base,dirs,files in os.walk(source,followlinks=False):
        root=Path(base)
        dirs[:]=sorted(d for d in dirs if not (root/d).is_symlink())
        for name in sorted(files):
            src=root/name
            if src.is_symlink() or not src.is_file(): continue
            relative=src.relative_to(source)
            dst=safe_target(dest,relative)
            if dst.exists() and not dst.is_file(): action='conflict'
            elif dst.exists() and digest(src)==digest(dst): action='unchanged'
            elif dst.exists() and not overwrite: action='conflict'
            else:
                action='replace' if dst.exists() else 'copy'
                if apply:
                    dst.parent.mkdir(parents=True,exist_ok=True)
                    fd,tmp=tempfile.mkstemp(dir=dst.parent,prefix='.syncwave-')
                    os.close(fd)
                    try:
                        shutil.copy2(src,tmp)
                        if digest(src)!=digest(Path(tmp)): raise ValueError('Source changed during copy')
                        if overwrite: os.replace(tmp,dst)
                        else: os.link(tmp,dst)
                    finally:
                        if os.path.exists(tmp): os.unlink(tmp)
            results.append({'path':relative.as_posix(),'action':action})
    return results
