pkgname = "zig-bin"
pkgver = "0.17.1"
pkgrel = 0
pkgdesc = "Zig programming language toolchain"
license = "MIT"
url = "https://ziglang.org"
source = f"{url}/download/{pkgver}/zig-x86_64-linux-{pkgver}.tar.xz"
sha256 = "3581863e3cbcfd0fce0efc682ce7e9e93da96668a977791d356a26d2a7e9b17a"


def install(self):
    self.install_license("LICENSE")
    self.install_files("lib", "usr/lib/zig/")
    self.install_file("zig", "usr/lib/zig/", mode=0o755)
    self.install_dir("usr/bin")
    self.install_link("usr/bin/zig", "../lib/zig/zig")
    self.install_files("doc", "usr/share/doc", name="zig")
