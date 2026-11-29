# FileName	[ Makefile ]
#
# PackageName	[ NuSMV ]
#
# Synopsis	[ Package-wide Makefile ]
#
# Description	[ Makefile for the user manual. Notice that to
#                 generate the user manual using this Makefile you
#                 need to have installed the texi2dvi program. ]
#
# Author	[Marco Roveri]
#
# Copyright	[Copyright (C) 1998-2001 by CMU and ITC-irst. 
#
# NuSMV version 2 is free software; you can redistribute it and/or 
# modify it under the terms of the GNU Lesser General Public 
# License as published by the Free Software Foundation; either 
# version 2 of the License, or (at your option) any later version.
#
# NuSMV version 2 is distributed in the hope that it will be useful, 
# but WITHOUT ANY WARRANTY; without even the implied warranty of 
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU 
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public 
# License along with this library; if not, write to the Free Software 
# Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307  USA.
#
# For more information of NuSMV see <http://nusmv.irst.itc.it>
# or email to <nusmv-users@irst.itc.it>.
# Please report bugs to <nusmv-users@irst.itc.it>.
#
# To contact the NuSMV development board, email to <nusmv@irst.itc.it>.]
#
# Revision	[$Id: Makefile,v 1.2.2.1 2002/10/24 09:24:48 nusmv Exp $]

# Default target:

default : all

#----------------------------------------------------------------------
# For disabling echoing of commands
#----------------------------------------------------------------------
# .SILENT:

#----------------------------------------------------------------------
# For safety
#----------------------------------------------------------------------

SHELL = /bin/sh
.SUFFIXES:
.SILENT:

#----------------------------------------------------------------------
# Main rules:
#----------------------------------------------------------------------

all: nusmv.dvi nusmv.ps nusmv.pdf nusmv.html

nusmv.dvi: nusmv.texi
	echo Generating nusmv.dvi
	texi2dvi nusmv.texi >/dev/null 2>&1

nusmv.ps: nusmv.texi nusmv.dvi
	echo Generating nusmv.ps
	dvips -o nusmv.ps nusmv.dvi >/dev/null 2>&1

nusmv.pdf: nusmv.texi nusmv.dvi nusmv.ps
	echo Generating nusmv.pdf
	ps2pdf -sPAPERSIZE=a4 -dParseDSCComments="false"\
		-dEmbedAllFonts="true" nusmv.ps nusmv.pdf

nusmv.html: nusmv.texi nusmv.dvi nusmv.ps nusmv.pdf  
	echo Generating nusmv*.html
	texi2html -split_chapter nusmv.texi

clean:
	echo Cleaning usr-man directory
	-rm -f *.cps *.cpss *.fns *.vrs *.op *.toc *.aux *.lot *.lof *.blg *.log *.cp *.fn *.tp *.vr *.pg *.ky

distclean: clean
	echo Removing nusmv.dvi nusmv.ps
	-rm -f nusmv.dvi nusmv.ps *.html
