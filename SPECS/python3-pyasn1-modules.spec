Name:           python3-pyasn1-modules
Version:        0.4.2
Release:        1%{?dist}
Summary:        ASN.1 modules for the pyasn1 library
Summary(ru):    Модули ASN.1 для библиотеки pyasn1
License:        BSD-2-Clause
URL:            https://pypi.python.org/pypi/pyasn1-modules
Source0:        https://files.pythonhosted.org/packages/e9/e6/78ebbb10a8c8e4b61a59249394a4a594c1a7af95593dc933a349c8d00964/pyasn1_modules-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3
Requires:       python3-pyasn1

%description
pyasn1-modules provides a collection of ASN.1 module definitions for various
protocols (e.g. LDAP, SNMP) to be used with the pyasn1 library.

%description -l ru
pyasn1-modules предоставляет набор ASN.1-спецификаций для различных протоколов
(например, LDAP, SNMP) для использования совместно с библиотекой pyasn1.

%prep
%autosetup -n pyasn1_modules-%{version}

# RU: Приводим shebang к python3 для корректной работы инструментов.
# EN: Normalize shebang to python3 for correct tool execution.
find . -type f -name '*.py' -exec sed -i '1{s@^\#!.*python@\#!%{__python3}@}' {} +

%build
%pyproject_wheel

%install
%pyproject_install

# RU: В исходном spec тесты запускались через shell-скрипты из ../tools и требовали нестандартной раскладки.
# RU: Для воспроизводимости и отсутствия сети %check отключён (как и было задумано).
# EN: In the original spec tests were driven by shell scripts from ../tools and required a non-standard layout.
# EN: For reproducibility and lack of network, %check is disabled (as intended).

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.4.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
