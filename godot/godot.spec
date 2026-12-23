%global appid org.godotengine.Godot
%global upstream_version %{version}-stable
%global release_url https://github.com/godotengine/godot-builds/releases/download/%{upstream_version}

# Upstream ships stripped binaries, so there is no debug information to extract.
%global debug_package %{nil}

Name:           godot
Version:        4.8
Release:        1%{?dist}
Summary:        Game engine and editor for 2D and 3D games

# Godot itself is MIT. The remaining licenses cover the third-party code and
# assets built into the official binary; see COPYRIGHT.txt for the breakdown.
License:        MIT AND AML-glslang AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND CC-BY-4.0 AND FTL AND IJG AND MIT-Modern-Variant AND MPL-2.0 AND OFL-1.1 AND Unicode-3.0 AND Unlicense AND X11 AND Zlib
URL:            https://godotengine.org/
# The binary archives contain only the editor executable. Licenses, desktop
# integration files, man page and shell completions come from the source release.
Source0:        %{release_url}/godot-%{upstream_version}.tar.xz
Source1:        %{release_url}/Godot_v%{upstream_version}_linux.x86_64.zip
Source2:        %{release_url}/Godot_v%{upstream_version}_linux.arm64.zip

ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  unzip

Requires:       hicolor-icon-theme
Requires:       shared-mime-info

# The editor loads these with dlopen(), so RPM cannot detect them.
Requires:       fontconfig%{?_isa}
Requires:       libglvnd-egl%{?_isa}
Requires:       libglvnd-glx%{?_isa}
Requires:       libwayland-client%{?_isa}
Requires:       libwayland-cursor%{?_isa}
Requires:       libwayland-egl%{?_isa}
Requires:       libX11%{?_isa}
Requires:       libXcursor%{?_isa}
Requires:       libXext%{?_isa}
Requires:       libXi%{?_isa}
Requires:       libXinerama%{?_isa}
Requires:       libxkbcommon%{?_isa}
Requires:       libXrandr%{?_isa}
Requires:       libXrender%{?_isa}
Requires:       vulkan-loader%{?_isa}
# Audio, window decorations, portals, controllers and text-to-speech.
Recommends:     alsa-lib%{?_isa}
Recommends:     dbus-libs%{?_isa}
Recommends:     libdecor%{?_isa}
Recommends:     libglvnd-gles%{?_isa}
Recommends:     pulseaudio-libs%{?_isa}
Recommends:     speech-dispatcher-libs%{?_isa}
Recommends:     systemd-libs%{?_isa}

%description
Godot is a cross-platform game engine and editor for creating 2D and 3D
games. This package contains the official build of the standard Godot editor,
with GDScript and GDExtension support. It does not include C# support.

%prep
%ifarch x86_64
%setup -q -n godot-%{upstream_version} -a 1
mv Godot_v%{upstream_version}_linux.x86_64 godot
%endif
%ifarch aarch64
%setup -q -n godot-%{upstream_version} -a 2
mv Godot_v%{upstream_version}_linux.arm64 godot
%endif

%build
# Nothing to build: this packages the official upstream binary.

%install
install -Dpm 0755 godot -t %{buildroot}%{_bindir}/
install -Dpm 0644 misc/dist/linux/%{appid}.desktop -t %{buildroot}%{_datadir}/applications/
install -Dpm 0644 misc/dist/linux/%{appid}.appdata.xml %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
install -Dpm 0644 misc/dist/linux/%{appid}.xml -t %{buildroot}%{_datadir}/mime/packages/
install -Dpm 0644 editor/icons/Godot.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/godot.svg
install -Dpm 0644 misc/dist/linux/godot.6 -t %{buildroot}%{_mandir}/man6/
install -Dpm 0644 misc/dist/shell/godot.bash-completion %{buildroot}%{bash_completions_dir}/godot
install -Dpm 0644 misc/dist/shell/_godot.zsh-completion %{buildroot}%{zsh_completions_dir}/_godot
install -Dpm 0644 misc/dist/shell/godot.fish -t %{buildroot}%{fish_completions_dir}/

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
%{buildroot}%{_bindir}/godot --headless --version

%files
%license LICENSE.txt COPYRIGHT.txt
%doc README.md
%{_bindir}/godot
%{_datadir}/applications/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_datadir}/mime/packages/%{appid}.xml
%{_datadir}/icons/hicolor/scalable/apps/godot.svg
%{_mandir}/man6/godot.6*
%{bash_completions_dir}/godot
%{zsh_completions_dir}/_godot
%{fish_completions_dir}/godot.fish

%changelog
%autochangelog
