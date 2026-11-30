Build inputs for the RE-HYPHEN newsletters (read by the scheduled build tasks).
This folder starts with a dot, so the server's `cp -R */ ~/public_html/` job never copies it to the website.
- rehyphen_system.tar.xz: build kit (sha256 ff459c62...c9e8); extract with tar xJf, creates rehyphen/
- mumbai_skyline.jpg: cover photo, copy to rehyphen/img/mumbai_skyline.jpg
- patches/: design and measurement patches, run in the order given in the build task
Check everything with: sha256sum -c SHA256SUMS
- patches/hyphen_btl.py: turns the patched kit into the Between the Lines kit (run last; see the Between the Lines build task)
