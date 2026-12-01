Name:		python-cron-converter
Version:	1.3.1
Release:	1
Summary:	Cron string parser and scheduler for Python
License:	MIT
Group:		Development/Python
URL:		https://github.com/Sonic0/cron-converter
Source0:	cron_converter-1.3.1.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Cron string parser and scheduler for Python.

%prep
%setup -q -n cron_converter-1.3.1

%files
%license LICENSE
%doc README.md
%{python_sitelib}/cron_converter
%{python_sitelib}/cron_converter-1.3.1.dist-info
