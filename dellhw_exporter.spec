%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: dellhw_exporter
Version: 2.3.0
Release: 1%{?dist}
Summary: Prometheus exporter for Dell hardware metrics via OMSA
License: ASL 2.0
URL:     https://github.com/galexrt/dellhw_exporter

Source0: https://github.com/galexrt/dellhw_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for Dell Hardware components using OMSA.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 2.3.0-1
- Update to 2.3.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- 2.3.0: [CHORE] Update base image to use Rocky Linux 9.8
- 2.2.0: [FEATURE] Generate source and container image SBOMs with Waybill, include
  the source SBOM in release tarballs, and upload both SBOMs to GitHub releases
- 2.1.0: [FIX] Use storage controller reports for physical disk collection on
  controllers without standalone pdisk reports
- 2.1.0: [FIX] Keep collectors enabled when availability checks pass
- 2.1.0: [CHORE] Update golang to 1.26.8
- Fix spec typos and normalize summary/changelog
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 2.0.0-1
- Initial packaging for the 2.0.0 branch
