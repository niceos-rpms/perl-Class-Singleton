Name:           perl-Class-Singleton
Version:        1.6
Release:        1%{?dist}
Summary:        Implementation of the Singleton design pattern for Perl
Summary(ru):    Реализация шаблона проектирования Singleton для Perl
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Class::Singleton
Source0:        https://cpan.metacpan.org/authors/id/S/SH/SHAY/Class-Singleton-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
Class::Singleton implements the Singleton design pattern for Perl. It provides a
simple base class that ensures only one instance of a given class is created,
offering a global point of access to that instance.

%description -l ru
Class::Singleton — Perl-модуль, реализующий шаблон проектирования Singleton. Он
предоставляет базовый класс, который гарантирует существование только одного
экземпляра класса и обеспечивает глобальную точку доступа к нему.

%prep
%setup -q -n Class-Singleton-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%doc Changes


%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
