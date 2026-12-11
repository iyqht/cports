pkgname = "niri-spicy"
pkgver = "26.04"
pkgrel = 0
build_style = "cargo"
make_dir = f"{pkgname}"
make_build_args = [
    "--no-default-features",
    "--features",
    "dbus,dinit,xdp-gnome-screencast",
]
make_check_args = [*make_build_args]
make_check_env = {"XDG_RUNTIME_DIR": "/tmp", "RAYON_NUM_THREADS": "2"}
hostmakedepends = [
    "cargo-auditable",
    "cmake",
    "pkgconf",
]
makedepends = [
    "cairo-devel",
    "glib-devel",
    "libdisplay-info-devel",
    "libinput-devel",
    "libseat-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "pango-devel",
    "pipewire-devel",
    "pixman-devel",
    "rust-std",
    "shaderc-devel",
    "udev-devel",
]
depends = ["xwayland-satellite", "!niri"]
checkdepends = ["xkeyboard-config"]
dynamic_shlibs = ["libEGL.so.1"]
pkgdesc = "Scrollable-tiling wayland compositor, with some out of tree spice"
license = "GPL-3.0-or-later"
url = "https://github.com/losnoco/niri"
source = [
    f"{url}/archive/refs/heads/spicy-main.tar.gz",
    "https://github.com/losnoco/smithay/archive/refs/heads/spicy-master.tar.gz",
]
sha256 = [
    "470eff2e8111c1122a37c872d2764437c2720147c501a3f7ceeea8a7c7406949",
    "3ea2fc8307208bb72c2790531913e316ea8e520655bd2f6483172d0a9dc9f41b",
]
# cross: generates completions using host binary
options = ["!cross"]

if self.profile.wordsize == 32:
    # rust libc time32 broken interaction with pipewire-rs
    # broken libspa_sys::timespec and pipewire_sys::timespec
    broken = "weird pipewire api stuff"

# TODO: dinit graphical user session service, --notify-fd, etc


def pre_prepare(self):
    self.mv(srcp="smithay-spicy-master", destp="smithay")
    self.mv(srcp=f"{pkgname}-main", destp=f"{pkgname}")


def build(self):
    self.do(
        "cargo",
        "build",
        "--frozen",
        "--release",
        "--target",
        "x86_64-chimera-linux-musl",
        wrksrc=f"{pkgname}",
    )


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"niri.{shell}", "w") as f:
            self.do(
                f"{pkgname}/{cargo.target_path(self, "niri")}",
                "completions",
                shell,
                stdout=f,
            )


def check(self):
    pass


def install(self):
    from cbuild.util import cargo

    self.install_bin(f"{pkgname}/{cargo.target_path(self, "niri")}")
    self.install_file(
        f"{pkgname}/resources/niri.desktop", "usr/share/wayland-sessions"
    )
    self.install_file(
        f"{pkgname}/resources/niri-portals.conf", "usr/share/xdg-desktop-portal"
    )
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"niri.{shell}", shell, "niri")
