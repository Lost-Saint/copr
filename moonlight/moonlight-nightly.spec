# Pins are refreshed by scripts/update-moonlight-git.sh.
%global commit 552bc3b59a2c9afd863a13d564da19d5f2827192
%global git_date 20261223T010948Z
%global base_version 6.2.0
# Submodules, recursively: GitHub archives don't include them.
%global common_c_commit b9260364ceec3cdf41cd617aab11a7a0bdbdbc6c
%global enet_commit dc2b340ad5014bdda041b331a118410569475e04
%global nanors_commit 5c1685d972b1b8c9d1d11891d13b446b38d37415
%global qmdnsengine_commit 920c097ffa742e2968290f15d4dde6693aec02e5
%global gamecontrollerdb_commit 3fcd764d7663159540146fc2840e044938581c1e
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           moonlight-nightly
Version:        %{base_version}^%{git_date}.g%{shortcommit}
Release:        %autorelease
Summary:        Nightly Moonlight game-streaming client

License:        GPL-3.0-or-later
URL:            https://github.com/moonlight-stream/moonlight-qt
Source0:        %{url}/archive/%{commit}/moonlight-qt-%{commit}.tar.gz
Source1:        https://github.com/moonlight-stream/moonlight-common-c/archive/%{common_c_commit}/moonlight-common-c-%{common_c_commit}.tar.gz
Source2:        https://github.com/cgutman/enet/archive/%{enet_commit}/enet-%{enet_commit}.tar.gz
Source3:        https://github.com/sleepybishop/nanors/archive/%{nanors_commit}/nanors-%{nanors_commit}.tar.gz
Source4:        https://github.com/cgutman/qmdnsengine/archive/%{qmdnsengine_commit}/qmdnsengine-%{qmdnsengine_commit}.tar.gz
Source5:        https://github.com/gabomdq/SDL_GameControllerDB/archive/%{gamecontrollerdb_commit}/SDL_GameControllerDB-%{gamecontrollerdb_commit}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  appstream
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libavcodec) >= 60
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libplacebo) >= 7.349.0
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-wayland)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(SDL2_ttf)
BuildRequires:  pkgconfig(vdpau)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)

Requires:       qt6-qtdeclarative

# Both packages install /usr/bin/moonlight.
Conflicts:      moonlight

%description
Moonlight is an open-source game-streaming client for Sunshine and NVIDIA
GameStream hosts. This package tracks the upstream master branch and is built
entirely from source, including its pinned Git submodules.

%prep
%setup -q -n moonlight-qt-%{commit}
# Unpack each submodule archive into its path (parents before children).
unpack() { mkdir -p "$2" && tar -xzf "$1" --strip-components=1 -C "$2"; }
unpack %{SOURCE1} moonlight-common-c/moonlight-common-c
unpack %{SOURCE2} moonlight-common-c/moonlight-common-c/enet
unpack %{SOURCE3} moonlight-common-c/moonlight-common-c/nanors
unpack %{SOURCE4} qmdnsengine/qmdnsengine
unpack %{SOURCE5} app/SDL_GameControllerDB

%build
qmake6 \
    "QMAKE_CFLAGS+=%{build_cflags}" \
    "QMAKE_CXXFLAGS+=%{build_cxxflags}" \
    "QMAKE_LFLAGS+=%{build_ldflags}" \
    "PREFIX=%{_prefix}" \
    "BINDIR=bin" \
    "DATADIR=share" \
    "CONFIG+=release" \
    moonlight-qt.pro

%make_build release

%install
%make_install INSTALL_ROOT=%{buildroot}

%check
desktop-file-validate \
    %{buildroot}%{_datadir}/applications/com.moonlight_stream.Moonlight.desktop
appstreamcli validate --no-net \
    %{buildroot}%{_datadir}/metainfo/com.moonlight_stream.Moonlight.appdata.xml

%files
%license LICENSE
%doc README.md
%{_bindir}/moonlight
%{_datadir}/applications/com.moonlight_stream.Moonlight.desktop
%{_datadir}/icons/hicolor/scalable/apps/moonlight.svg
%{_datadir}/metainfo/com.moonlight_stream.Moonlight.appdata.xml

%changelog
%autochangelog
