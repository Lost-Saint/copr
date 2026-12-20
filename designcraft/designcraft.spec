%global debug_package %{nil}

Name:           designcraft
Version:        0.23.0
Release:        1%{?dist}
Summary:        Native page layout and publishing app

License:        (MIT OR Apache-2.0) AND OFL-1.1
URL:            https://getartcraft.com/apps/designcraft
Source0:        https://github.com/storytold/designcraft/releases/download/v%{version}/designcraft-%{version}-linux-x86_64.tar.gz
Source1:        https://github.com/storytold/designcraft/releases/download/v%{version}/designcraft-%{version}-linux-aarch64.tar.gz
Source2:        https://github.com/storytold/designcraft/releases/download/v%{version}/SHA256SUMS.txt

ExclusiveArch:  x86_64 aarch64

BuildRequires:  appstream
BuildRequires:  desktop-file-utils

%global appid ai.storyteller.%{name}
%global app_root %{name}-%{version}-linux-%{_arch}
%global with_font_licenses 1
%global with_notice 1

%description
DesignCraft is a native page layout and publishing app from the ArtCraft team.

%prep
%setup -q -c -T -n %{name}-%{version}

%ifarch x86_64
archive=%{name}-%{version}-linux-x86_64.tar.gz
binary_archive=%{SOURCE0}
%elifarch aarch64
archive=%{name}-%{version}-linux-aarch64.tar.gz
binary_archive=%{SOURCE1}
%endif
expected_checksum=$(awk -v filename="$archive" '$2 == filename { print $1 }' "%{SOURCE2}")
if [ -z "$expected_checksum" ]; then
    echo "No checksum found for $archive" >&2
    exit 1
fi
printf '%s  %s\n' "$expected_checksum" "$binary_archive" | sha256sum --check --strict -
tar -xzf "$binary_archive" --no-same-owner --no-same-permissions

%build
# Upstream provides prebuilt Linux binaries.

%install
install -D -m 0755 %{app_root}/bin/%{name} \
    %{buildroot}%{_bindir}/%{name}
install -D -m 0755 %{app_root}/bin/%{name}-cli \
    %{buildroot}%{_bindir}/%{name}-cli
install -d %{buildroot}%{_datadir}
cp -a %{app_root}/share/. %{buildroot}%{_datadir}/

install -d %{buildroot}%{_licensedir}/%{name}
mv %{buildroot}%{_docdir}/%{name}/LICENSE-APACHE \
    %{buildroot}%{_licensedir}/%{name}/
mv %{buildroot}%{_docdir}/%{name}/LICENSE-MIT \
    %{buildroot}%{_licensedir}/%{name}/
%if %{with_font_licenses}
mv %{buildroot}%{_docdir}/%{name}/OFL-*.txt \
    %{buildroot}%{_licensedir}/%{name}/
%endif

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstreamcli validate --no-net \
    %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml

%files
%license %{_licensedir}/%{name}/LICENSE-APACHE
%license %{_licensedir}/%{name}/LICENSE-MIT
%if %{with_font_licenses}
%license %{_licensedir}/%{name}/OFL-*.txt
%endif
%doc %{_docdir}/%{name}/README.md
%if %{with_notice}
%doc %{_docdir}/%{name}/NOTICE
%endif
%{_bindir}/%{name}
%{_bindir}/%{name}-cli
%{_datadir}/applications/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/%{appid}.png
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_datadir}/mime/packages/%{appid}.xml
%{_datadir}/thumbnailers/%{appid}.thumbnailer
%{_datadir}/bash-completion/completions/%{name}-cli
%{_datadir}/fish/vendor_completions.d/%{name}-cli.fish
%{_datadir}/zsh/site-functions/_%{name}-cli
%{_mandir}/man1/%{name}-cli*.1*

%changelog
%autochangelog
