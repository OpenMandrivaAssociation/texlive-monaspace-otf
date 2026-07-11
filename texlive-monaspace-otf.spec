%global tl_name monaspace-otf
%global tl_revision 77682

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1
Release:	%{tl_revision}.1
Summary:	OpenType MonaSpace fonts with fontspec support
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/monaspace-otf
License:	ofl lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/monaspace-otf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/monaspace-otf.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides the OpenType MonaSpace fonts with fontspec support
for LuaLaTeX and XeTeX, with or without ligatures. The fonts come in
five styles (Argon, Krypton, Neon, Radon, Xenon) and five weights
(ExtraLight, Light, Regular, Medium, SemiBold), and with healing
support. See https://monaspace.githubnext.com for further information.

