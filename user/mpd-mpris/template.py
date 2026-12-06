pkgname = "mpd-mpris"
pkgver = "0.4.4"
pkgrel = 0
build_style = "go"
make_build_args = ["./cmd/mpd-mpris"]
hostmakedepends = ["dinit-chimera", "go", "mpd"]
depends = ["mpd"]
pkgdesc = "MPRIS protocol implementation for MPD"
license = "MIT"
url = "https://github.com/natsukagami/mpd-mpris"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "bf3ae299f2a6d3269b85f0e8a61d41c7bce0af2b8fc44916dc8f98a784f7ff9d"


def install(self):
    self.install_bin(f"build/{pkgname}")
    self.install_license("LICENSE")
    self.install_service(self.files_path / "mpd-mpris.user")
