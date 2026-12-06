pkgname = "fcitx5-lotus"
pkgver = "7.0.3"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_INSTALL_PREFIX=/usr",
    "-DCMAKE_INSTALL_LIBDIR=/usr/lib",
]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gcc",
    "ninja",
    "pkgconf",
]
makedepends = [
    "acl-progs",
    "dbus-devel",
    "fcitx5-devel",
    "gettext",
    "libinput-devel",
    "libnotify-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtsvg-devel",
    "wayland-devel",
]
pkgdesc = "Vietnamese input method for fcitx5"
license = "GPL-3.0-or-later"
url = "https://github.com/LotusInputMethod/fcitx5-lotus"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "b12dcbd5a05368e6b60b38802d03334f88534450da2f0f770eda53da48a4e812"


def post_build(self):
    self.install_license("LICENSE")


def post_install(self):
    self.install_service(self.files_path / "fcitx5-lotus")
