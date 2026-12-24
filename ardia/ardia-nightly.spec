# Upstream installs to /usr/lib/ardia on every architecture.
%global ardia_dir %{_prefix}/lib/ardia

# Prebuilt upstream binaries: there is no debug information to extract, and
# they should be shipped unmodified.
%global debug_package %{nil}
%global __strip /usr/bin/true
%global _build_id_links none

# Keep the private libraries out of the RPM dependency graph. The Qt shims are
# optional and only loaded when the matching Qt is already in use.
%global __provides_exclude_from ^%{ardia_dir}/.*$
%global __requires_exclude_from ^%{ardia_dir}/libqt[56]_shim\\.so$
%global __requires_exclude ^libwayland-client\\.so\\.0.*$

Name:           ardia-nightly
Version:        0.2.53~nightly.10
Release:        1%{?dist}
Summary:        Chromium-based web browser with a tab sidebar (nightly)

# Tags look like v0.2.53-nightly.9; "~" sorts nightlies before the final release.
%global upstream_version %(echo %{version} | tr "~" "-")
%global forge_url https://github.com/ardia-browser/ardia
%global raw_url https://raw.githubusercontent.com/ardia-browser/ardia/v%{upstream_version}

# Ardia with its engine is GPL-3.0-only because of the Helium patches. Its own
# sources are Apache-2.0; see NOTICE for the bundled Chromium (BSD-3-Clause)
# and MIT components.
License:        GPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://ardia.dev/
Source0:        %{forge_url}/releases/download/v%{upstream_version}/Ardia-%{upstream_version}-linux-x64.tar.xz
Source1:        %{forge_url}/releases/download/v%{upstream_version}/Ardia-%{upstream_version}-linux-arm64.tar.xz
# The binary archives do not include the license texts.
Source2:        %{raw_url}/LICENSE
Source3:        %{raw_url}/LICENSE.Apache-2.0
Source4:        %{raw_url}/NOTICE

ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils
BuildRequires:  libxml2

Requires:       ca-certificates
Requires:       hicolor-icon-theme
Requires:       liberation-fonts
# Authenticates the user before saved passwords are shown.
Requires:       polkit
Requires:       xdg-utils
# Loaded with dlopen(), so RPM cannot detect them.
Requires:       gtk3%{?_isa}
Requires:       libglvnd-egl%{?_isa}
Requires:       libglvnd-glx%{?_isa}
Requires:       libsecret%{?_isa}
# Used by the optional command line plugin's installer.
Recommends:     curl
Recommends:     mesa-dri-drivers%{?_isa}
Recommends:     mesa-vulkan-drivers%{?_isa}

Provides:       webclient
# Both packages install to the same upstream path.
Conflicts:      ardia

%description
Ardia is a Chromium-based web browser that keeps tabs in a collapsible sidebar,
with pinned pages, folders, separate profiles and Split View. It includes
uBlock Origin and Helium's privacy patches, and can import spaces from Arc.

This package contains the official upstream nightly build, which may be
unstable. Updates are delivered through DNF instead of Ardia's built-in updater.

%prep
%ifarch x86_64
%setup -q -n ardia
%endif
%ifarch aarch64
%setup -q -T -b 1 -n ardia
%endif
cp -p %{SOURCE2} %{SOURCE3} %{SOURCE4} .

# RPM owns the installation, so drop the polkit action that lets the built-in
# updater replace these files as root.
sed -i '/<action id="dev.ardia.linux.update">/,/<\/action>/d' \
    share/polkit-1/actions/dev.ardia.linux.policy

%build
# Nothing to build: this packages the official upstream binaries.

%install
install -d %{buildroot}%{ardia_dir}
cp -a lib/ardia/. %{buildroot}%{ardia_dir}/
# Tells Ardia that RPM manages its updates.
echo rpm > %{buildroot}%{ardia_dir}/package-manager
# Chromium's fallback sandbox where user namespaces are unavailable.
chmod 4755 %{buildroot}%{ardia_dir}/chrome-sandbox

install -d %{buildroot}%{_bindir}
ln -s ../lib/ardia/ardia-launch %{buildroot}%{_bindir}/ardia

desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    share/applications/ardia*.desktop
install -Dpm 0644 share/icons/hicolor/256x256/apps/ardia.png \
    -t %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/
install -Dpm 0644 share/polkit-1/actions/dev.ardia.linux.policy \
    -t %{buildroot}%{_datadir}/polkit-1/actions/

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/ardia*.desktop
test "$(cat %{buildroot}%{ardia_dir}/VERSION)" = "%{upstream_version}"
policy=%{buildroot}%{_datadir}/polkit-1/actions/dev.ardia.linux.policy
xmllint --nonet --noout "$policy"
grep -q 'dev.ardia.linux.reauthenticate' "$policy"
! grep -q 'dev.ardia.linux.update' "$policy"

%files
%license LICENSE LICENSE.Apache-2.0 NOTICE
%{_bindir}/ardia
%{ardia_dir}/
%{_datadir}/applications/ardia.desktop
%{_datadir}/applications/ardia-import.desktop
%{_datadir}/applications/ardia-little.desktop
%{_datadir}/applications/ardia-settings.desktop
%{_datadir}/icons/hicolor/256x256/apps/ardia.png
%{_datadir}/polkit-1/actions/dev.ardia.linux.policy

%changelog
%autochangelog
