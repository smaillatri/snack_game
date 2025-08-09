Name:           snake-game
Version:        1.0
Release:        1%{?dist}
Summary:        Simple Snake Game using pygame

License:        MIT
URL:            https://example.com/snake-game
Source0:        snake.py

BuildArch:      noarch
Requires:       python3
Requires:       python3-pygame

%description
A simple snake game implemented in Python using pygame.

%prep

%build

%install
mkdir -p %{buildroot}%{_bindir}
install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/snake-game

%files
%{_bindir}/snake-game

%changelog
* Fri Aug 08 2025 Your Name <youremail@example.com> - 1.0-1
- Initial RPM release