%bcond_without tests
%bcond_without weak_deps

%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
%global __provides_exclude_from ^/opt/ros/jazzy/.*$
%global __requires_exclude_from ^/opt/ros/jazzy/.*$

%global __cmake_in_source_build 1

Name:           ros-jazzy-mvsim
Version:        2.3.4
Release:        1%{?dist}%{?release_suffix}
Summary:        ROS mvsim package

License:        BSD-3-Clause
URL:            https://wiki.ros.org/mvsim
Source0:        %{name}-%{version}.tar.gz

Requires:       cli11-devel
Requires:       cppzmq-devel
Requires:       eigen3-devel
Requires:       protobuf-compiler
Requires:       protobuf-devel
Requires:       pybind11-devel
Requires:       python%{python3_pkgversion}-yaml
Requires:       python3-protobuf
Requires:       ros-jazzy-controller-manager
Requires:       ros-jazzy-diagnostic-msgs
Requires:       ros-jazzy-diff-drive-controller
Requires:       ros-jazzy-hardware-interface
Requires:       ros-jazzy-joint-state-broadcaster
Requires:       ros-jazzy-mecanum-drive-controller
Requires:       ros-jazzy-mrpt-imgui
Requires:       ros-jazzy-mrpt-imgui-vendor
Requires:       ros-jazzy-mrpt-libros-bridge
Requires:       ros-jazzy-mrpt-maps >= 3.6.0
Requires:       ros-jazzy-mrpt-tfest
Requires:       ros-jazzy-mrpt-topography
Requires:       ros-jazzy-nav-msgs
Requires:       ros-jazzy-robot-state-publisher
Requires:       ros-jazzy-ros2launch
Requires:       ros-jazzy-sensor-msgs
Requires:       ros-jazzy-simulation-interfaces
Requires:       ros-jazzy-stereo-msgs
Requires:       ros-jazzy-tf2
Requires:       ros-jazzy-tf2-geometry-msgs
Requires:       ros-jazzy-visualization-msgs
Requires:       tbb-devel
Requires:       unzip
Requires:       wget
Requires:       ros-jazzy-ros-workspace
BuildRequires:  cli11-devel
BuildRequires:  cmake3
BuildRequires:  cppzmq-devel
BuildRequires:  eigen3-devel
BuildRequires:  protobuf-compiler
BuildRequires:  protobuf-devel
BuildRequires:  pybind11-devel
BuildRequires:  python3-protobuf
BuildRequires:  ros-jazzy-ament-cmake
BuildRequires:  ros-jazzy-ament-cmake-gmock
BuildRequires:  ros-jazzy-ament-cmake-gtest
BuildRequires:  ros-jazzy-ament-cmake-xmllint
BuildRequires:  ros-jazzy-controller-manager
BuildRequires:  ros-jazzy-diagnostic-msgs
BuildRequires:  ros-jazzy-hardware-interface
BuildRequires:  ros-jazzy-mrpt-imgui
BuildRequires:  ros-jazzy-mrpt-imgui-vendor
BuildRequires:  ros-jazzy-mrpt-libros-bridge
BuildRequires:  ros-jazzy-mrpt-maps >= 3.6.0
BuildRequires:  ros-jazzy-mrpt-tfest
BuildRequires:  ros-jazzy-mrpt-topography
BuildRequires:  ros-jazzy-nav-msgs
BuildRequires:  ros-jazzy-ros-environment
BuildRequires:  ros-jazzy-sensor-msgs
BuildRequires:  ros-jazzy-simulation-interfaces
BuildRequires:  ros-jazzy-stereo-msgs
BuildRequires:  ros-jazzy-tf2
BuildRequires:  ros-jazzy-tf2-geometry-msgs
BuildRequires:  ros-jazzy-visualization-msgs
BuildRequires:  tbb-devel
BuildRequires:  unzip
BuildRequires:  wget
BuildRequires:  ros-jazzy-ros-workspace
Provides:       %{name}-devel = %{version}-%{release}
Provides:       %{name}-doc = %{version}-%{release}
Provides:       %{name}-runtime = %{version}-%{release}

%if 0%{?with_tests}
BuildRequires:  ros-jazzy-ament-lint-auto
BuildRequires:  ros-jazzy-ament-lint-common
%endif

%description
A lightweight multivehicle simulation framework.

%prep
%autosetup -p1

%build
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
mkdir -p .obj-%{_target_platform} && cd .obj-%{_target_platform}
%cmake3 \
    -UINCLUDE_INSTALL_DIR \
    -ULIB_INSTALL_DIR \
    -USYSCONF_INSTALL_DIR \
    -USHARE_INSTALL_PREFIX \
    -ULIB_SUFFIX \
    -DCMAKE_INSTALL_PREFIX="/opt/ros/jazzy" \
    -DAMENT_PREFIX_PATH="/opt/ros/jazzy" \
    -DCMAKE_PREFIX_PATH="/opt/ros/jazzy" \
    -DSETUPTOOLS_DEB_LAYOUT=OFF \
%if !0%{?with_tests}
    -DBUILD_TESTING=OFF \
%endif
    ..

%make_build

%install
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
%make_install -C .obj-%{_target_platform}

%if 0%{?with_tests}
%check
# Look for a Makefile target with a name indicating that it runs tests
TEST_TARGET=$(%__make -qp -C .obj-%{_target_platform} | sed "s/^\(test\|check\):.*/\\1/;t f;d;:f;q0")
if [ -n "$TEST_TARGET" ]; then
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
CTEST_OUTPUT_ON_FAILURE=1 \
    %make_build -C .obj-%{_target_platform} $TEST_TARGET || echo "RPM TESTS FAILED"
else echo "RPM TESTS SKIPPED"; fi
%endif

%files
/opt/ros/jazzy

%changelog
* Mon Dec 28 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.4-1
- Autogenerated by Bloom

* Mon Dec 21 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.3-1
- Autogenerated by Bloom

* Wed Dec 16 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.2-1
- Autogenerated by Bloom

* Fri Dec 11 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.1-1
- Autogenerated by Bloom

* Tue Dec 01 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.3.0-1
- Autogenerated by Bloom

* Sat Nov 14 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.2.0-1
- Autogenerated by Bloom

* Wed Nov 11 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.1.0-1
- Autogenerated by Bloom

* Sun Nov 01 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 2.0.0-1
- Autogenerated by Bloom

* Sun Oct 04 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.6.0-1
- Autogenerated by Bloom

* Wed Sep 30 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.5.0-1
- Autogenerated by Bloom

* Fri Jul 17 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.4.0-1
- Autogenerated by Bloom

* Tue Mar 17 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.3.0-1
- Autogenerated by Bloom

* Tue Feb 24 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.2.0-1
- Autogenerated by Bloom

* Mon Feb 16 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.1.0-1
- Autogenerated by Bloom

* Sun Feb 08 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 1.0.0-1
- Autogenerated by Bloom

* Thu Jan 29 2026 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.16.0-1
- Autogenerated by Bloom

* Mon Dec 29 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.15.0-1
- Autogenerated by Bloom

* Mon Nov 10 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.14.2-1
- Autogenerated by Bloom

* Fri Nov 07 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.14.1-1
- Autogenerated by Bloom

* Sun Jul 06 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.14.0-1
- Autogenerated by Bloom

* Wed May 28 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.13.3-1
- Autogenerated by Bloom

* Wed Feb 05 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.13.2-1
- Autogenerated by Bloom

* Tue Feb 04 2025 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.13.1-1
- Autogenerated by Bloom

* Tue Dec 24 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.13.0-1
- Autogenerated by Bloom

* Wed Dec 04 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.12.0-1
- Autogenerated by Bloom

* Thu Oct 17 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.11.1-1
- Autogenerated by Bloom

* Sat Oct 12 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.11.0-1
- Autogenerated by Bloom

* Wed Aug 28 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.10.0-1
- Autogenerated by Bloom

* Thu May 23 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.9.4-1
- Autogenerated by Bloom

* Fri Apr 19 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.9.2-2
- Autogenerated by Bloom

* Thu Mar 21 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.9.2-1
- Autogenerated by Bloom

* Thu Mar 14 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.9.1-1
- Autogenerated by Bloom

* Wed Mar 06 2024 Jose-Luis Blanco-Claraco <jlblanco@ual.es> - 0.8.3-2
- Autogenerated by Bloom

