/* A Bison parser, made by GNU Bison 2.1.  */

/* Skeleton parser for Yacc-like parsing with Bison,
   Copyright (C) 1984, 1989, 1990, 2000, 2001, 2002, 2003, 2004, 2005 Free Software Foundation, Inc.

   This program is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 2, or (at your option)
   any later version.

   This program is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with this program; if not, write to the Free Software
   Foundation, Inc., 51 Franklin Street, Fifth Floor,
   Boston, MA 02110-1301, USA.  */

/* As a special exception, when this file is copied by Bison into a
   Bison output file, you may use that output file without restriction.
   This special exception was added by the Free Software Foundation
   in version 1.24 of Bison.  */

/* Tokens.  */
#ifndef YYTOKENTYPE
# define YYTOKENTYPE
   /* Put the tokens into the symbol table, so that GDB and other debuggers
      know about them.  */
   enum yytokentype {
     OR = 258,
     AND = 259,
     IMPLY = 260,
     EQUIV = 261,
     NEG = 262,
     TWODOTS = 263,
     FUTURE = 264,
     GLOBAL = 265,
     UNTIL = 266,
     RELEASES = 267,
     NEXT = 268,
     ONCE = 269,
     HISTORY = 270,
     SINCE = 271,
     TRIGGERED = 272,
     PREV = 273,
     NOTPREVNOT = 274,
     PLUS = 275,
     MINUS = 276,
     TIMES = 277,
     DIVIDE = 278,
     MOD = 279,
     EQUAL = 280,
     NOTEQUAL = 281,
     LE = 282,
     GE = 283,
     LT = 284,
     GT = 285,
     UNION = 286,
     SETIN = 287,
     UMINUS = 288,
     ATOM = 289,
     NUMBER = 290,
     CASE = 291,
     ESAC = 292,
     XOR = 293,
     XNOR = 294
   };
#endif
/* Tokens.  */
#define OR 258
#define AND 259
#define IMPLY 260
#define EQUIV 261
#define NEG 262
#define TWODOTS 263
#define FUTURE 264
#define GLOBAL 265
#define UNTIL 266
#define RELEASES 267
#define NEXT 268
#define ONCE 269
#define HISTORY 270
#define SINCE 271
#define TRIGGERED 272
#define PREV 273
#define NOTPREVNOT 274
#define PLUS 275
#define MINUS 276
#define TIMES 277
#define DIVIDE 278
#define MOD 279
#define EQUAL 280
#define NOTEQUAL 281
#define LE 282
#define GE 283
#define LT 284
#define GT 285
#define UNION 286
#define SETIN 287
#define UMINUS 288
#define ATOM 289
#define NUMBER 290
#define CASE 291
#define ESAC 292
#define XOR 293
#define XNOR 294




#if ! defined (YYSTYPE) && ! defined (YYSTYPE_IS_DECLARED)
#line 75 "yacc.y"
typedef union YYSTYPE {
  node *node_ptr;
  char *str_ptr;
      } YYSTYPE;
/* Line 1403 of yacc.c.  */
#line 121 "parser.h"
# define yystype YYSTYPE /* obsolescent; will be withdrawn */
# define YYSTYPE_IS_DECLARED 1
# define YYSTYPE_IS_TRIVIAL 1
#endif

extern YYSTYPE yylval;



