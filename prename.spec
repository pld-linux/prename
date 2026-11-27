Summary:	Perl script to rename multiple files
Name:		prename
Version:	1.15
Release:	1
License:	GPL+ or Artistic
Group:		Applications/System
URL:		https://metacpan.org/release/rename
Source0:	https://cpan.metacpan.org/authors/id/P/PE/PEDERST/rename-%{version}.tar.gz
# Source0-md5:	f8e8383eb75364fd25c149e48e497019
# This patch renames the executable from rename to prename
Patch0:		%{name}-namechange.patch
BuildRequires:	perl-devel
BuildArch:	noarch

%description
Prename renames the file names supplied according to the rule
specified as the first argument. The argument is a Perl expression
which is expected to modify the $_ string for at least some of the
file names specified.

%prep
%setup -q -n rename-%{version}
mv bin/rename.PL bin/prename.PL
%patch -P0 -p1

%build
%{__perl} Makefile.PL \
	PREFIX=%{_prefix} \
	INSTALLSITEMAN1DIR=%{_mandir}/man1 \
	NO_PACKLIST=1
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} pure_install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
