Name:           gettext
Version:        0.26
Release:        1%{?dist}
Summary:        Tools for internationalization and localization of software
Summary(ru):    Инструменты для интернационализации и локализации программного обеспечения
License:        GPL-3.0-or-later and LGPL-2.0-or-later and GFDL-1.2-or-later
URL:            http://www.gnu.org/software/gettext
Source0:        http://ftp.gnu.org/gnu/gettext/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       libgcc
Requires:       libstdc++
Requires:       %{name}-libs = %{version}-%{release}

Provides:       gettext-common-devel = %{version}-%{release}
Provides:       emacs-gettext = %{version}-%{release}

%description
GNU gettext provides a set of tools and documentation for producing multi-lingual
messages in programs. It includes utilities for creating, updating, and managing
message catalogs and translations.

%description -l ru
Пакет gettext предоставляет набор инструментов для интернационализации и
локализации программного обеспечения. Он позволяет переводить текстовые сообщения
программ на различные языки и включает утилиты для создания, обновления и
управления переводами.

%package        devel
Summary:        Development files for applications using gettext
Summary(ru):    Файлы разработки для приложений, использующих gettext
License:        LGPL-2.0-or-later and GPL-3.0-or-later and GFDL-1.2-or-later
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-libs = %{version}-%{release}
Requires:       diffutils
Requires:       xz

%description    devel
This subpackage contains development files for gettext, including headers, linker
symlinks, pkg-config data (where applicable), aclocal macros, and documentation.

%description -l ru devel
Данный подпакет содержит файлы для разработчиков, включая заголовочные файлы,
библиотеки/ссылки для линковщика, макросы aclocal и документацию для разработки
приложений с использованием gettext.

%package        libs
Summary:        Libraries for gettext
Summary(ru):    Библиотеки gettext
License:        LGPL-2.0-or-later and GPL-3.0-or-later

%description    libs
This subpackage contains the runtime shared libraries provided by gettext.

%description -l ru libs
Данный подпакет содержит разделяемые библиотеки времени выполнения, поставляемые
gettext.

%package        mingw
Summary:        MinGW gettext support (compatibility placeholder)
Summary(ru):    Поддержка gettext для MinGW (заглушка совместимости)
License:        LGPL-2.0-or-later and GPL-3.0-or-later

%description    mingw
MinGW-related gettext content placeholder, kept for compatibility with the
original spec layout.

%description -l ru mingw
Заглушка для содержимого gettext, связанного с MinGW; сохранено для совместимости
со структурой исходного spec.

%prep
%setup -q -n gettext-%{version}

%build
%configure \
    --docdir=%{_docdir}/%{name}-%{version} \
    --disable-silent-rules \
    --disable-static \
    --enable-shared \
    --without-emacs

%make_build

%install
%make_install
rm -rf %{buildroot}%{_docdir}/gettext-%{version}/examples \
       %{buildroot}%{_infodir}

chmod -v 0755 %{buildroot}/usr/lib/preloadable_libintl.so

%find_lang %{name} --all-name

%if 0%{?with_check}
%check
make %{?_smp_mflags} check
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post libs -p /sbin/ldconfig
%postun libs -p /sbin/ldconfig

%files -f %{name}.lang
%defattr(-,root,root)
%{_bindir}/*
%{_libexecdir}/gettext/*
%{_datadir}/%{name}/*
%{_datadir}/%{name}-%{version}/*

%files libs
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/*.so.*
%attr(0755,root,root) %{_libdir}/libgettextlib-0.*.so
%attr(0755,root,root) %{_libdir}/libgettextsrc-0.*.so

%files devel
%defattr(-,root,root)
%{_libdir}/*.so
%exclude %{_libdir}/libgettextlib-0.*.so
%exclude %{_libdir}/libgettextsrc-0.*.so
%{_includedir}/*
%{_datadir}/aclocal/*
%{_mandir}/*
%{_docdir}/*

%files mingw
# /usr/lib/GNU.Gettext.dll
# /usr/lib/gettext/GNU.Gettext.dll
# /usr/lib/gettext/msgfmt.net.exe
# /usr/lib/gettext/msgunfmt.net.exe

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 0.26-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
