%global appid org.prismlauncher.PrismLauncher

Name:             prismlauncher
Version:          12.0.0
Release:          1%{?dist}
Summary:          Minecraft launcher with ability to manage multiple instances
# see COPYING.md for more information
# each file in the source also contains a SPDX-License-Identifier header that declares its license
License:          GPL-3.0-only AND Apache-2.0 AND LGPL-3.0-only AND GPL-3.0-or-later AND GPL-2.0-or-later AND ISC AND OFL-1.1 AND LGPL-2.1-only AND MIT AND BSD-2-Clause-FreeBSD AND BSD-3-Clause AND LGPL-3.0-or-later
URL:              https://prismlauncher.org/
Source0:          https://github.com/PrismLauncher/PrismLauncher/releases/download/%{version}/%{name}-%{version}.tar.gz

BuildRequires:    cmake >= 3.25
BuildRequires:    extra-cmake-modules
BuildRequires:    gcc-c++
BuildRequires:    java-25-openjdk-devel
BuildRequires:    desktop-file-utils
BuildRequires:    libappstream-glib
BuildRequires:    cmake(Qt6Concurrent) >= 6.8
BuildRequires:    cmake(Qt6Core) >= 6.8
BuildRequires:    cmake(Qt6OpenGL) >= 6.8
BuildRequires:    cmake(Qt6Gui) >= 6.8
BuildRequires:    cmake(Qt6Network) >= 6.8
BuildRequires:    cmake(Qt6Test) >= 6.8
BuildRequires:    cmake(Qt6Widgets) >= 6.8
BuildRequires:    cmake(Qt6Xml) >= 6.8
BuildRequires:    cmake(Qt6NetworkAuth) >= 6.8
BuildRequires:    tomlplusplus-devel
BuildRequires:    vulkan-headers
BuildRequires:    pkgconfig(libqrencode)
BuildRequires:    pkgconfig(libarchive)
BuildRequires:    pkgconfig(gamemode)

BuildRequires:    pkgconfig(libcmark)
BuildRequires:    pkgconfig(scdoc)
BuildRequires:    pkgconfig(zlib)

Requires:         qt6-qtimageformats
Requires:         qt6-qtsvg
Requires:         javapackages-filesystem
Recommends:       java-25-openjdk

# xrandr needed for LWJGL [2.9.2, 3) https://github.com/LWJGL/lwjgl/issues/128
Recommends:       xrandr
# libflite needed for using narrator in minecraft
Recommends:       flite

# Prism supports enabling gamemode
Suggests:         gamemode

Obsoletes:        %{name}-qt5-nightly <= 9.4

%description
A custom launcher for Minecraft that allows you to easily manage
multiple installations of Minecraft at once (Fork of MultiMC)

%prep
%autosetup -n PrismLauncher-%{version}

# Fedora's javac no longer supports the Java 7 target.
sed -i 's/-target 7 -source 7/--release 8/' libraries/{launcher,javacheck}/CMakeLists.txt

%build
%if 0%{?fedora} > 43
export CXXFLAGS="%{build_cxxflags} -Wno-error=sfinae-incomplete"
%endif
%cmake \
    -DLauncher_BUILD_PLATFORM=fedora-copr \
    -DLauncher_ENABLE_JAVA_DOWNLOADER=ON \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
# The upstream template registers the same URL scheme twice.
sed -i "s|x-scheme-handler/prismlauncher;x-scheme-handler/prismlauncher;|x-scheme-handler/prismlauncher;|" \
    %{buildroot}%{_datadir}/applications/%{appid}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/%{appid}.metainfo.xml

%files
%doc README.md
%license LICENSE COPYING.md
%{_bindir}/%{name}
%{_datadir}/PrismLauncher/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_datadir}/icons/hicolor/256x256/apps/%{appid}.png
%{_datadir}/mime/packages/%{appid}.xml
%{_datadir}/qlogging-categories6/prismlauncher.categories
%{_mandir}/man?/prismlauncher.*
%{_datadir}/metainfo/%{appid}.metainfo.xml

%changelog
%autochangelog
