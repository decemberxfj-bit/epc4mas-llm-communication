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

/* Written by Richard Stallman by simplifying the original so called
   ``semantic'' parser.  */

/* All symbols defined below should begin with yy or YY, to avoid
   infringing on user name space.  This should be done even for local
   variables, as they might otherwise be expanded by user macros.
   There are some unavoidable exceptions within include files to
   define necessary library symbols; they are noted "INFRINGES ON
   USER NAME SPACE" below.  */

/* Identify Bison output.  */
#define YYBISON 1

/* Bison version.  */
#define YYBISON_VERSION "2.1"

/* Skeleton name.  */
#define YYSKELETON_NAME "yacc.c"

/* Pure parsers.  */
#define YYPURE 0

/* Using locations.  */
#define YYLSP_NEEDED 0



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




/* Copy the first part of user declarations.  */
#line 41 "yacc.y"

#include <stdio.h>
#include "l2s.h"

extern node *Specf;      /* spec formula */
extern char yytext[];



/* Enabling traces.  */
#ifndef YYDEBUG
# define YYDEBUG 0
#endif

/* Enabling verbose error messages.  */
#ifdef YYERROR_VERBOSE
# undef YYERROR_VERBOSE
# define YYERROR_VERBOSE 1
#else
# define YYERROR_VERBOSE 0
#endif

/* Enabling the token table.  */
#ifndef YYTOKEN_TABLE
# define YYTOKEN_TABLE 0
#endif

#if ! defined (YYSTYPE) && ! defined (YYSTYPE_IS_DECLARED)
#line 75 "yacc.y"
typedef union YYSTYPE {
  node *node_ptr;
  char *str_ptr;
      } YYSTYPE;
/* Line 191 of yacc.c.  */
#line 177 "parser.c"
# define yystype YYSTYPE /* obsolescent; will be withdrawn */
# define YYSTYPE_IS_DECLARED 1
# define YYSTYPE_IS_TRIVIAL 1
#endif



/* Copy the second part of user declarations.  */


/* Line 219 of yacc.c.  */
#line 189 "parser.c"

#if ! defined (YYSIZE_T) && defined (__SIZE_TYPE__)
# define YYSIZE_T __SIZE_TYPE__
#endif
#if ! defined (YYSIZE_T) && defined (size_t)
# define YYSIZE_T size_t
#endif
#if ! defined (YYSIZE_T) && (defined (__STDC__) || defined (__cplusplus))
# include <stddef.h> /* INFRINGES ON USER NAME SPACE */
# define YYSIZE_T size_t
#endif
#if ! defined (YYSIZE_T)
# define YYSIZE_T unsigned int
#endif

#ifndef YY_
# if YYENABLE_NLS
#  if ENABLE_NLS
#   include <libintl.h> /* INFRINGES ON USER NAME SPACE */
#   define YY_(msgid) dgettext ("bison-runtime", msgid)
#  endif
# endif
# ifndef YY_
#  define YY_(msgid) msgid
# endif
#endif

#if ! defined (yyoverflow) || YYERROR_VERBOSE

/* The parser invokes alloca or malloc; define the necessary symbols.  */

# ifdef YYSTACK_USE_ALLOCA
#  if YYSTACK_USE_ALLOCA
#   ifdef __GNUC__
#    define YYSTACK_ALLOC __builtin_alloca
#   else
#    define YYSTACK_ALLOC alloca
#    if defined (__STDC__) || defined (__cplusplus)
#     include <stdlib.h> /* INFRINGES ON USER NAME SPACE */
#     define YYINCLUDED_STDLIB_H
#    endif
#   endif
#  endif
# endif

# ifdef YYSTACK_ALLOC
   /* Pacify GCC's `empty if-body' warning. */
#  define YYSTACK_FREE(Ptr) do { /* empty */; } while (0)
#  ifndef YYSTACK_ALLOC_MAXIMUM
    /* The OS might guarantee only one guard page at the bottom of the stack,
       and a page size can be as small as 4096 bytes.  So we cannot safely
       invoke alloca (N) if N exceeds 4096.  Use a slightly smaller number
       to allow for a few compiler-allocated temporary stack slots.  */
#   define YYSTACK_ALLOC_MAXIMUM 4032 /* reasonable circa 2005 */
#  endif
# else
#  define YYSTACK_ALLOC YYMALLOC
#  define YYSTACK_FREE YYFREE
#  ifndef YYSTACK_ALLOC_MAXIMUM
#   define YYSTACK_ALLOC_MAXIMUM ((YYSIZE_T) -1)
#  endif
#  ifdef __cplusplus
extern "C" {
#  endif
#  ifndef YYMALLOC
#   define YYMALLOC malloc
#   if (! defined (malloc) && ! defined (YYINCLUDED_STDLIB_H) \
	&& (defined (__STDC__) || defined (__cplusplus)))
void *malloc (YYSIZE_T); /* INFRINGES ON USER NAME SPACE */
#   endif
#  endif
#  ifndef YYFREE
#   define YYFREE free
#   if (! defined (free) && ! defined (YYINCLUDED_STDLIB_H) \
	&& (defined (__STDC__) || defined (__cplusplus)))
void free (void *); /* INFRINGES ON USER NAME SPACE */
#   endif
#  endif
#  ifdef __cplusplus
}
#  endif
# endif
#endif /* ! defined (yyoverflow) || YYERROR_VERBOSE */


#if (! defined (yyoverflow) \
     && (! defined (__cplusplus) \
	 || (defined (YYSTYPE_IS_TRIVIAL) && YYSTYPE_IS_TRIVIAL)))

/* A type that is properly aligned for any stack member.  */
union yyalloc
{
  short int yyss;
  YYSTYPE yyvs;
  };

/* The size of the maximum gap between one aligned stack and the next.  */
# define YYSTACK_GAP_MAXIMUM (sizeof (union yyalloc) - 1)

/* The size of an array large to enough to hold all stacks, each with
   N elements.  */
# define YYSTACK_BYTES(N) \
     ((N) * (sizeof (short int) + sizeof (YYSTYPE))			\
      + YYSTACK_GAP_MAXIMUM)

/* Copy COUNT objects from FROM to TO.  The source and destination do
   not overlap.  */
# ifndef YYCOPY
#  if defined (__GNUC__) && 1 < __GNUC__
#   define YYCOPY(To, From, Count) \
      __builtin_memcpy (To, From, (Count) * sizeof (*(From)))
#  else
#   define YYCOPY(To, From, Count)		\
      do					\
	{					\
	  YYSIZE_T yyi;				\
	  for (yyi = 0; yyi < (Count); yyi++)	\
	    (To)[yyi] = (From)[yyi];		\
	}					\
      while (0)
#  endif
# endif

/* Relocate STACK from its old location to the new one.  The
   local variables YYSIZE and YYSTACKSIZE give the old and new number of
   elements in the stack, and YYPTR gives the new location of the
   stack.  Advance YYPTR to a properly aligned location for the next
   stack.  */
# define YYSTACK_RELOCATE(Stack)					\
    do									\
      {									\
	YYSIZE_T yynewbytes;						\
	YYCOPY (&yyptr->Stack, Stack, yysize);				\
	Stack = &yyptr->Stack;						\
	yynewbytes = yystacksize * sizeof (*Stack) + YYSTACK_GAP_MAXIMUM; \
	yyptr += yynewbytes / sizeof (*yyptr);				\
      }									\
    while (0)

#endif

#if defined (__STDC__) || defined (__cplusplus)
   typedef signed char yysigned_char;
#else
   typedef short int yysigned_char;
#endif

/* YYFINAL -- State number of the termination state. */
#define YYFINAL  43
/* YYLAST -- Last index in YYTABLE.  */
#define YYLAST   211

/* YYNTOKENS -- Number of terminals. */
#define YYNTOKENS  50
/* YYNNTS -- Number of nonterminals. */
#define YYNNTS  13
/* YYNRULES -- Number of rules. */
#define YYNRULES  58
/* YYNRULES -- Number of states. */
#define YYNSTATES  110

/* YYTRANSLATE(YYLEX) -- Bison symbol number corresponding to YYLEX.  */
#define YYUNDEFTOK  2
#define YYMAXUTOK   294

#define YYTRANSLATE(YYX)						\
  ((unsigned int) (YYX) <= YYMAXUTOK ? yytranslate[YYX] : YYUNDEFTOK)

/* YYTRANSLATE[YYLEX] -- Bison symbol number corresponding to YYLEX.  */
static const unsigned char yytranslate[] =
{
       0,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
      42,    43,     2,     2,    47,     2,    46,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,    40,    41,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,    44,     2,    45,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,    48,     2,    49,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     1,     2,     3,     4,
       5,     6,     7,     8,     9,    10,    11,    12,    13,    14,
      15,    16,    17,    18,    19,    20,    21,    22,    23,    24,
      25,    26,    27,    28,    29,    30,    31,    32,    33,    34,
      35,    36,    37,    38,    39
};

#if YYDEBUG
/* YYPRHS[YYN] -- Index of the first RHS symbol of rule number YYN in
   YYRHS.  */
static const unsigned char yyprhs[] =
{
       0,     0,     3,     5,     7,    11,    15,    19,    23,    24,
      30,    32,    36,    38,    42,    44,    48,    52,    56,    60,
      63,    66,    69,    72,    75,    78,    81,    84,    88,    92,
      94,    96,   101,   105,   109,   111,   114,   117,   119,   121,
     123,   127,   129,   131,   135,   139,   143,   147,   151,   155,
     159,   163,   167,   171,   175,   179,   183,   187,   191
};

/* YYRHS -- A `-1'-separated list of the rules' RHS. */
static const yysigned_char yyrhs[] =
{
      51,     0,    -1,    52,    -1,    54,    -1,    54,     5,    52,
      -1,    52,     6,    54,    -1,    52,    38,    54,    -1,    52,
      39,    54,    -1,    -1,    52,    40,    52,    41,    53,    -1,
      55,    -1,    54,     3,    55,    -1,    56,    -1,    55,     4,
      56,    -1,    57,    -1,    56,    11,    57,    -1,    56,    16,
      57,    -1,    56,    12,    57,    -1,    56,    17,    57,    -1,
       7,    57,    -1,    13,    57,    -1,    10,    57,    -1,     9,
      57,    -1,    18,    57,    -1,    19,    57,    -1,    15,    57,
      -1,    14,    57,    -1,    42,    52,    43,    -1,    36,    53,
      37,    -1,    62,    -1,    34,    -1,    58,    44,    62,    45,
      -1,    58,    46,    58,    -1,    58,    46,    59,    -1,    35,
      -1,    20,    35,    -1,    21,    35,    -1,    34,    -1,    59,
      -1,    60,    -1,    61,    47,    60,    -1,    58,    -1,    59,
      -1,    42,    62,    43,    -1,    62,    20,    62,    -1,    62,
      21,    62,    -1,    62,    22,    62,    -1,    62,    23,    62,
      -1,    62,    24,    62,    -1,    62,    25,    62,    -1,    62,
      26,    62,    -1,    62,    29,    62,    -1,    62,    30,    62,
      -1,    62,    27,    62,    -1,    62,    28,    62,    -1,    48,
      61,    49,    -1,    59,     8,    59,    -1,    62,    31,    62,
      -1,    62,    32,    62,    -1
};

/* YYRLINE[YYN] -- source line where rule number YYN was defined.  */
static const unsigned char yyrline[] =
{
       0,    84,    84,    86,    87,    88,    89,    90,    92,    93,
      96,    97,    99,   100,   102,   103,   104,   105,   106,   108,
     109,   110,   111,   112,   113,   114,   115,   116,   117,   118,
     121,   122,   123,   124,   127,   128,   130,   134,   135,   138,
     139,   142,   143,   144,   145,   146,   147,   148,   149,   150,
     151,   152,   153,   154,   155,   156,   157,   158,   159
};
#endif

#if YYDEBUG || YYERROR_VERBOSE || YYTOKEN_TABLE
/* YYTNAME[SYMBOL-NUM] -- String name of the symbol SYMBOL-NUM.
   First, the terminals, then, starting at YYNTOKENS, nonterminals. */
static const char *const yytname[] =
{
  "$end", "error", "$undefined", "OR", "AND", "IMPLY", "EQUIV", "NEG",
  "TWODOTS", "FUTURE", "GLOBAL", "UNTIL", "RELEASES", "NEXT", "ONCE",
  "HISTORY", "SINCE", "TRIGGERED", "PREV", "NOTPREVNOT", "PLUS", "MINUS",
  "TIMES", "DIVIDE", "MOD", "EQUAL", "NOTEQUAL", "LE", "GE", "LT", "GT",
  "UNION", "SETIN", "UMINUS", "ATOM", "NUMBER", "CASE", "ESAC", "XOR",
  "XNOR", "':'", "';'", "'('", "')'", "'['", "']'", "'.'", "','", "'{'",
  "'}'", "$accept", "ltlformula", "ltlf", "case_body", "orexpr", "andexpr",
  "untilexpr", "atomexpr", "term", "number", "constant", "neatomset",
  "smvexpr", 0
};
#endif

# ifdef YYPRINT
/* YYTOKNUM[YYLEX-NUM] -- Internal token number corresponding to
   token YYLEX-NUM.  */
static const unsigned short int yytoknum[] =
{
       0,   256,   257,   258,   259,   260,   261,   262,   263,   264,
     265,   266,   267,   268,   269,   270,   271,   272,   273,   274,
     275,   276,   277,   278,   279,   280,   281,   282,   283,   284,
     285,   286,   287,   288,   289,   290,   291,   292,   293,   294,
      58,    59,    40,    41,    91,    93,    46,    44,   123,   125
};
# endif

/* YYR1[YYN] -- Symbol number of symbol that rule YYN derives.  */
static const unsigned char yyr1[] =
{
       0,    50,    51,    52,    52,    52,    52,    52,    53,    53,
      54,    54,    55,    55,    56,    56,    56,    56,    56,    57,
      57,    57,    57,    57,    57,    57,    57,    57,    57,    57,
      58,    58,    58,    58,    59,    59,    59,    60,    60,    61,
      61,    62,    62,    62,    62,    62,    62,    62,    62,    62,
      62,    62,    62,    62,    62,    62,    62,    62,    62
};

/* YYR2[YYN] -- Number of symbols composing right hand side of rule YYN.  */
static const unsigned char yyr2[] =
{
       0,     2,     1,     1,     3,     3,     3,     3,     0,     5,
       1,     3,     1,     3,     1,     3,     3,     3,     3,     2,
       2,     2,     2,     2,     2,     2,     2,     3,     3,     1,
       1,     4,     3,     3,     1,     2,     2,     1,     1,     1,
       3,     1,     1,     3,     3,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     3,     3,     3,     3,     3
};

/* YYDEFACT[STATE-NAME] -- Default rule to reduce with in state
   STATE-NUM when YYTABLE doesn't specify something else to do.  Zero
   means the default is an error.  */
static const unsigned char yydefact[] =
{
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,    30,    34,     8,     0,     0,     0,     2,     3,    10,
      12,    14,    41,    42,    29,    19,    22,    21,    20,    26,
      25,    23,    24,    35,    36,     0,     0,     0,    29,    37,
      38,    39,     0,     1,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,    28,    27,    43,     0,    55,     5,     6,     7,    11,
       4,    13,    15,    17,    16,    18,     0,     0,    32,    33,
      56,    44,    45,    46,    47,    48,    49,    50,    53,    54,
      51,    52,    57,    58,     0,    40,     0,    31,     8,     9
};

/* YYDEFGOTO[NTERM-NUM]. */
static const yysigned_char yydefgoto[] =
{
      -1,    16,    35,    36,    18,    19,    20,    21,    22,    23,
      41,    42,    24
};

/* YYPACT[STATE-NUM] -- Index in YYTABLE of the portion describing
   STATE-NUM.  */
#define YYPACT_NINF -34
static const short int yypact[] =
{
      76,    76,    76,    76,    76,    76,    76,    76,    76,   -32,
     -28,   -34,   -34,    76,    76,   -19,    14,    36,    68,    19,
       9,   -34,    54,    20,   155,   -34,   -34,   -34,   -34,   -34,
     -34,   -34,   -34,   -34,   -34,    23,    47,    21,   131,   -34,
     -34,   -34,    56,   -34,    76,    76,    76,    76,    76,    76,
      76,    76,    76,    76,    67,   -16,   -11,    67,    67,    67,
      67,    67,    67,    67,    67,    67,    67,    67,    67,    67,
      76,   -34,   -34,   -34,   -19,   -34,    74,    74,    74,    19,
      36,     9,   -34,   -34,   -34,   -34,    67,   105,    54,   -34,
     -34,   142,   142,    40,    40,   181,   155,   155,   155,   155,
     155,   155,   168,   118,     0,   -34,   131,   -34,    76,   -34
};

/* YYPGOTO[NTERM-NUM].  */
static const yysigned_char yypgoto[] =
{
     -34,   -34,     8,   -15,   -33,    45,    50,    29,    49,     2,
      32,   -34,   -14
};

/* YYTABLE[YYPACT[STATE-NUM]].  What to do in state STATE-NUM.  If
   positive, shift that token.  If negative, reduce the rule which
   number is the opposite.  If zero, do what YYDEFACT says.
   If YYTABLE_NINF, syntax error.  */
#define YYTABLE_NINF -1
static const unsigned char yytable[] =
{
      38,     9,    10,    33,     9,    10,    44,    34,    17,     9,
      10,    76,    77,    78,    43,    39,    12,    40,    11,    12,
      50,    51,    37,    49,    12,    52,    53,    44,    56,    44,
      25,    26,    27,    28,    29,    30,    31,    32,    45,    46,
      87,   108,    44,    91,    92,    93,    94,    95,    96,    97,
      98,    99,   100,   101,   102,   103,    80,    89,    90,    45,
      46,    45,    46,    70,    72,    62,    63,    64,    65,    66,
      67,    47,   106,    48,    45,    46,    40,    47,   104,    82,
      83,    84,    85,     1,    71,     2,     3,     9,    10,     4,
       5,     6,    79,   109,     7,     8,     9,    10,    54,    81,
      55,    11,    12,    74,    88,    75,   105,     0,     0,    86,
      11,    12,    13,     0,     0,    15,     0,     0,    14,     0,
       0,     0,     0,     0,    15,    57,    58,    59,    60,    61,
      62,    63,    64,    65,    66,    67,    68,    69,    57,    58,
      59,    60,    61,    62,    63,    64,    65,    66,    67,     0,
     107,    57,    58,    59,    60,    61,    62,    63,    64,    65,
      66,    67,    68,    69,    59,    60,     0,    62,    63,    64,
      65,    66,    67,     0,    73,    57,    58,    59,    60,    61,
      62,    63,    64,    65,    66,    67,    68,    69,    57,    58,
      59,    60,    61,    62,    63,    64,    65,    66,    67,     0,
      69,    57,    58,    59,    60,     0,    62,    63,    64,    65,
      66,    67
};

static const yysigned_char yycheck[] =
{
      14,    20,    21,    35,    20,    21,     6,    35,     0,    20,
      21,    44,    45,    46,     0,    34,    35,    15,    34,    35,
      11,    12,    14,     4,    35,    16,    17,     6,     8,     6,
       1,     2,     3,     4,     5,     6,     7,     8,    38,    39,
      54,    41,     6,    57,    58,    59,    60,    61,    62,    63,
      64,    65,    66,    67,    68,    69,    48,    55,    56,    38,
      39,    38,    39,    40,    43,    25,    26,    27,    28,    29,
      30,     3,    86,     5,    38,    39,    74,     3,    70,    50,
      51,    52,    53,     7,    37,     9,    10,    20,    21,    13,
      14,    15,    47,   108,    18,    19,    20,    21,    44,    49,
      46,    34,    35,    47,    55,    49,    74,    -1,    -1,    42,
      34,    35,    36,    -1,    -1,    48,    -1,    -1,    42,    -1,
      -1,    -1,    -1,    -1,    48,    20,    21,    22,    23,    24,
      25,    26,    27,    28,    29,    30,    31,    32,    20,    21,
      22,    23,    24,    25,    26,    27,    28,    29,    30,    -1,
      45,    20,    21,    22,    23,    24,    25,    26,    27,    28,
      29,    30,    31,    32,    22,    23,    -1,    25,    26,    27,
      28,    29,    30,    -1,    43,    20,    21,    22,    23,    24,
      25,    26,    27,    28,    29,    30,    31,    32,    20,    21,
      22,    23,    24,    25,    26,    27,    28,    29,    30,    -1,
      32,    20,    21,    22,    23,    -1,    25,    26,    27,    28,
      29,    30
};

/* YYSTOS[STATE-NUM] -- The (internal number of the) accessing
   symbol of state STATE-NUM.  */
static const unsigned char yystos[] =
{
       0,     7,     9,    10,    13,    14,    15,    18,    19,    20,
      21,    34,    35,    36,    42,    48,    51,    52,    54,    55,
      56,    57,    58,    59,    62,    57,    57,    57,    57,    57,
      57,    57,    57,    35,    35,    52,    53,    52,    62,    34,
      59,    60,    61,     0,     6,    38,    39,     3,     5,     4,
      11,    12,    16,    17,    44,    46,     8,    20,    21,    22,
      23,    24,    25,    26,    27,    28,    29,    30,    31,    32,
      40,    37,    43,    43,    47,    49,    54,    54,    54,    55,
      52,    56,    57,    57,    57,    57,    42,    62,    58,    59,
      59,    62,    62,    62,    62,    62,    62,    62,    62,    62,
      62,    62,    62,    62,    52,    60,    62,    45,    41,    53
};

#define yyerrok		(yyerrstatus = 0)
#define yyclearin	(yychar = YYEMPTY)
#define YYEMPTY		(-2)
#define YYEOF		0

#define YYACCEPT	goto yyacceptlab
#define YYABORT		goto yyabortlab
#define YYERROR		goto yyerrorlab


/* Like YYERROR except do call yyerror.  This remains here temporarily
   to ease the transition to the new meaning of YYERROR, for GCC.
   Once GCC version 2 has supplanted version 1, this can go.  */

#define YYFAIL		goto yyerrlab

#define YYRECOVERING()  (!!yyerrstatus)

#define YYBACKUP(Token, Value)					\
do								\
  if (yychar == YYEMPTY && yylen == 1)				\
    {								\
      yychar = (Token);						\
      yylval = (Value);						\
      yytoken = YYTRANSLATE (yychar);				\
      YYPOPSTACK;						\
      goto yybackup;						\
    }								\
  else								\
    {								\
      yyerror (YY_("syntax error: cannot back up")); \
      YYERROR;							\
    }								\
while (0)


#define YYTERROR	1
#define YYERRCODE	256


/* YYLLOC_DEFAULT -- Set CURRENT to span from RHS[1] to RHS[N].
   If N is 0, then set CURRENT to the empty location which ends
   the previous symbol: RHS[0] (always defined).  */

#define YYRHSLOC(Rhs, K) ((Rhs)[K])
#ifndef YYLLOC_DEFAULT
# define YYLLOC_DEFAULT(Current, Rhs, N)				\
    do									\
      if (N)								\
	{								\
	  (Current).first_line   = YYRHSLOC (Rhs, 1).first_line;	\
	  (Current).first_column = YYRHSLOC (Rhs, 1).first_column;	\
	  (Current).last_line    = YYRHSLOC (Rhs, N).last_line;		\
	  (Current).last_column  = YYRHSLOC (Rhs, N).last_column;	\
	}								\
      else								\
	{								\
	  (Current).first_line   = (Current).last_line   =		\
	    YYRHSLOC (Rhs, 0).last_line;				\
	  (Current).first_column = (Current).last_column =		\
	    YYRHSLOC (Rhs, 0).last_column;				\
	}								\
    while (0)
#endif


/* YY_LOCATION_PRINT -- Print the location on the stream.
   This macro was not mandated originally: define only if we know
   we won't break user code: when these are the locations we know.  */

#ifndef YY_LOCATION_PRINT
# if YYLTYPE_IS_TRIVIAL
#  define YY_LOCATION_PRINT(File, Loc)			\
     fprintf (File, "%d.%d-%d.%d",			\
              (Loc).first_line, (Loc).first_column,	\
              (Loc).last_line,  (Loc).last_column)
# else
#  define YY_LOCATION_PRINT(File, Loc) ((void) 0)
# endif
#endif


/* YYLEX -- calling `yylex' with the right arguments.  */

#ifdef YYLEX_PARAM
# define YYLEX yylex (YYLEX_PARAM)
#else
# define YYLEX yylex ()
#endif

/* Enable debugging if requested.  */
#if YYDEBUG

# ifndef YYFPRINTF
#  include <stdio.h> /* INFRINGES ON USER NAME SPACE */
#  define YYFPRINTF fprintf
# endif

# define YYDPRINTF(Args)			\
do {						\
  if (yydebug)					\
    YYFPRINTF Args;				\
} while (0)

# define YY_SYMBOL_PRINT(Title, Type, Value, Location)		\
do {								\
  if (yydebug)							\
    {								\
      YYFPRINTF (stderr, "%s ", Title);				\
      yysymprint (stderr,					\
                  Type, Value);	\
      YYFPRINTF (stderr, "\n");					\
    }								\
} while (0)

/*------------------------------------------------------------------.
| yy_stack_print -- Print the state stack from its BOTTOM up to its |
| TOP (included).                                                   |
`------------------------------------------------------------------*/

#if defined (__STDC__) || defined (__cplusplus)
static void
yy_stack_print (short int *bottom, short int *top)
#else
static void
yy_stack_print (bottom, top)
    short int *bottom;
    short int *top;
#endif
{
  YYFPRINTF (stderr, "Stack now");
  for (/* Nothing. */; bottom <= top; ++bottom)
    YYFPRINTF (stderr, " %d", *bottom);
  YYFPRINTF (stderr, "\n");
}

# define YY_STACK_PRINT(Bottom, Top)				\
do {								\
  if (yydebug)							\
    yy_stack_print ((Bottom), (Top));				\
} while (0)


/*------------------------------------------------.
| Report that the YYRULE is going to be reduced.  |
`------------------------------------------------*/

#if defined (__STDC__) || defined (__cplusplus)
static void
yy_reduce_print (int yyrule)
#else
static void
yy_reduce_print (yyrule)
    int yyrule;
#endif
{
  int yyi;
  unsigned long int yylno = yyrline[yyrule];
  YYFPRINTF (stderr, "Reducing stack by rule %d (line %lu), ",
             yyrule - 1, yylno);
  /* Print the symbols being reduced, and their result.  */
  for (yyi = yyprhs[yyrule]; 0 <= yyrhs[yyi]; yyi++)
    YYFPRINTF (stderr, "%s ", yytname[yyrhs[yyi]]);
  YYFPRINTF (stderr, "-> %s\n", yytname[yyr1[yyrule]]);
}

# define YY_REDUCE_PRINT(Rule)		\
do {					\
  if (yydebug)				\
    yy_reduce_print (Rule);		\
} while (0)

/* Nonzero means print parse trace.  It is left uninitialized so that
   multiple parsers can coexist.  */
int yydebug;
#else /* !YYDEBUG */
# define YYDPRINTF(Args)
# define YY_SYMBOL_PRINT(Title, Type, Value, Location)
# define YY_STACK_PRINT(Bottom, Top)
# define YY_REDUCE_PRINT(Rule)
#endif /* !YYDEBUG */


/* YYINITDEPTH -- initial size of the parser's stacks.  */
#ifndef	YYINITDEPTH
# define YYINITDEPTH 200
#endif

/* YYMAXDEPTH -- maximum size the stacks can grow to (effective only
   if the built-in stack extension method is used).

   Do not make this value too large; the results are undefined if
   YYSTACK_ALLOC_MAXIMUM < YYSTACK_BYTES (YYMAXDEPTH)
   evaluated with infinite-precision integer arithmetic.  */

#ifndef YYMAXDEPTH
# define YYMAXDEPTH 10000
#endif



#if YYERROR_VERBOSE

# ifndef yystrlen
#  if defined (__GLIBC__) && defined (_STRING_H)
#   define yystrlen strlen
#  else
/* Return the length of YYSTR.  */
static YYSIZE_T
#   if defined (__STDC__) || defined (__cplusplus)
yystrlen (const char *yystr)
#   else
yystrlen (yystr)
     const char *yystr;
#   endif
{
  const char *yys = yystr;

  while (*yys++ != '\0')
    continue;

  return yys - yystr - 1;
}
#  endif
# endif

# ifndef yystpcpy
#  if defined (__GLIBC__) && defined (_STRING_H) && defined (_GNU_SOURCE)
#   define yystpcpy stpcpy
#  else
/* Copy YYSRC to YYDEST, returning the address of the terminating '\0' in
   YYDEST.  */
static char *
#   if defined (__STDC__) || defined (__cplusplus)
yystpcpy (char *yydest, const char *yysrc)
#   else
yystpcpy (yydest, yysrc)
     char *yydest;
     const char *yysrc;
#   endif
{
  char *yyd = yydest;
  const char *yys = yysrc;

  while ((*yyd++ = *yys++) != '\0')
    continue;

  return yyd - 1;
}
#  endif
# endif

# ifndef yytnamerr
/* Copy to YYRES the contents of YYSTR after stripping away unnecessary
   quotes and backslashes, so that it's suitable for yyerror.  The
   heuristic is that double-quoting is unnecessary unless the string
   contains an apostrophe, a comma, or backslash (other than
   backslash-backslash).  YYSTR is taken from yytname.  If YYRES is
   null, do not copy; instead, return the length of what the result
   would have been.  */
static YYSIZE_T
yytnamerr (char *yyres, const char *yystr)
{
  if (*yystr == '"')
    {
      size_t yyn = 0;
      char const *yyp = yystr;

      for (;;)
	switch (*++yyp)
	  {
	  case '\'':
	  case ',':
	    goto do_not_strip_quotes;

	  case '\\':
	    if (*++yyp != '\\')
	      goto do_not_strip_quotes;
	    /* Fall through.  */
	  default:
	    if (yyres)
	      yyres[yyn] = *yyp;
	    yyn++;
	    break;

	  case '"':
	    if (yyres)
	      yyres[yyn] = '\0';
	    return yyn;
	  }
    do_not_strip_quotes: ;
    }

  if (! yyres)
    return yystrlen (yystr);

  return yystpcpy (yyres, yystr) - yyres;
}
# endif

#endif /* YYERROR_VERBOSE */



#if YYDEBUG
/*--------------------------------.
| Print this symbol on YYOUTPUT.  |
`--------------------------------*/

#if defined (__STDC__) || defined (__cplusplus)
static void
yysymprint (FILE *yyoutput, int yytype, YYSTYPE *yyvaluep)
#else
static void
yysymprint (yyoutput, yytype, yyvaluep)
    FILE *yyoutput;
    int yytype;
    YYSTYPE *yyvaluep;
#endif
{
  /* Pacify ``unused variable'' warnings.  */
  (void) yyvaluep;

  if (yytype < YYNTOKENS)
    YYFPRINTF (yyoutput, "token %s (", yytname[yytype]);
  else
    YYFPRINTF (yyoutput, "nterm %s (", yytname[yytype]);


# ifdef YYPRINT
  if (yytype < YYNTOKENS)
    YYPRINT (yyoutput, yytoknum[yytype], *yyvaluep);
# endif
  switch (yytype)
    {
      default:
        break;
    }
  YYFPRINTF (yyoutput, ")");
}

#endif /* ! YYDEBUG */
/*-----------------------------------------------.
| Release the memory associated to this symbol.  |
`-----------------------------------------------*/

#if defined (__STDC__) || defined (__cplusplus)
static void
yydestruct (const char *yymsg, int yytype, YYSTYPE *yyvaluep)
#else
static void
yydestruct (yymsg, yytype, yyvaluep)
    const char *yymsg;
    int yytype;
    YYSTYPE *yyvaluep;
#endif
{
  /* Pacify ``unused variable'' warnings.  */
  (void) yyvaluep;

  if (!yymsg)
    yymsg = "Deleting";
  YY_SYMBOL_PRINT (yymsg, yytype, yyvaluep, yylocationp);

  switch (yytype)
    {

      default:
        break;
    }
}


/* Prevent warnings from -Wmissing-prototypes.  */

#ifdef YYPARSE_PARAM
# if defined (__STDC__) || defined (__cplusplus)
int yyparse (void *YYPARSE_PARAM);
# else
int yyparse ();
# endif
#else /* ! YYPARSE_PARAM */
#if defined (__STDC__) || defined (__cplusplus)
int yyparse (void);
#else
int yyparse ();
#endif
#endif /* ! YYPARSE_PARAM */



/* The look-ahead symbol.  */
int yychar;

/* The semantic value of the look-ahead symbol.  */
YYSTYPE yylval;

/* Number of syntax errors so far.  */
int yynerrs;



/*----------.
| yyparse.  |
`----------*/

#ifdef YYPARSE_PARAM
# if defined (__STDC__) || defined (__cplusplus)
int yyparse (void *YYPARSE_PARAM)
# else
int yyparse (YYPARSE_PARAM)
  void *YYPARSE_PARAM;
# endif
#else /* ! YYPARSE_PARAM */
#if defined (__STDC__) || defined (__cplusplus)
int
yyparse (void)
#else
int
yyparse ()
    ;
#endif
#endif
{
  
  int yystate;
  int yyn;
  int yyresult;
  /* Number of tokens to shift before error messages enabled.  */
  int yyerrstatus;
  /* Look-ahead token as an internal (translated) token number.  */
  int yytoken = 0;

  /* Three stacks and their tools:
     `yyss': related to states,
     `yyvs': related to semantic values,
     `yyls': related to locations.

     Refer to the stacks thru separate pointers, to allow yyoverflow
     to reallocate them elsewhere.  */

  /* The state stack.  */
  short int yyssa[YYINITDEPTH];
  short int *yyss = yyssa;
  short int *yyssp;

  /* The semantic value stack.  */
  YYSTYPE yyvsa[YYINITDEPTH];
  YYSTYPE *yyvs = yyvsa;
  YYSTYPE *yyvsp;



#define YYPOPSTACK   (yyvsp--, yyssp--)

  YYSIZE_T yystacksize = YYINITDEPTH;

  /* The variables used to return semantic value and location from the
     action routines.  */
  YYSTYPE yyval;


  /* When reducing, the number of symbols on the RHS of the reduced
     rule.  */
  int yylen;

  YYDPRINTF ((stderr, "Starting parse\n"));

  yystate = 0;
  yyerrstatus = 0;
  yynerrs = 0;
  yychar = YYEMPTY;		/* Cause a token to be read.  */

  /* Initialize stack pointers.
     Waste one element of value and location stack
     so that they stay on the same level as the state stack.
     The wasted elements are never initialized.  */

  yyssp = yyss;
  yyvsp = yyvs;

  goto yysetstate;

/*------------------------------------------------------------.
| yynewstate -- Push a new state, which is found in yystate.  |
`------------------------------------------------------------*/
 yynewstate:
  /* In all cases, when you get here, the value and location stacks
     have just been pushed. so pushing a state here evens the stacks.
     */
  yyssp++;

 yysetstate:
  *yyssp = yystate;

  if (yyss + yystacksize - 1 <= yyssp)
    {
      /* Get the current used size of the three stacks, in elements.  */
      YYSIZE_T yysize = yyssp - yyss + 1;

#ifdef yyoverflow
      {
	/* Give user a chance to reallocate the stack. Use copies of
	   these so that the &'s don't force the real ones into
	   memory.  */
	YYSTYPE *yyvs1 = yyvs;
	short int *yyss1 = yyss;


	/* Each stack pointer address is followed by the size of the
	   data in use in that stack, in bytes.  This used to be a
	   conditional around just the two extra args, but that might
	   be undefined if yyoverflow is a macro.  */
	yyoverflow (YY_("memory exhausted"),
		    &yyss1, yysize * sizeof (*yyssp),
		    &yyvs1, yysize * sizeof (*yyvsp),

		    &yystacksize);

	yyss = yyss1;
	yyvs = yyvs1;
      }
#else /* no yyoverflow */
# ifndef YYSTACK_RELOCATE
      goto yyexhaustedlab;
# else
      /* Extend the stack our own way.  */
      if (YYMAXDEPTH <= yystacksize)
	goto yyexhaustedlab;
      yystacksize *= 2;
      if (YYMAXDEPTH < yystacksize)
	yystacksize = YYMAXDEPTH;

      {
	short int *yyss1 = yyss;
	union yyalloc *yyptr =
	  (union yyalloc *) YYSTACK_ALLOC (YYSTACK_BYTES (yystacksize));
	if (! yyptr)
	  goto yyexhaustedlab;
	YYSTACK_RELOCATE (yyss);
	YYSTACK_RELOCATE (yyvs);

#  undef YYSTACK_RELOCATE
	if (yyss1 != yyssa)
	  YYSTACK_FREE (yyss1);
      }
# endif
#endif /* no yyoverflow */

      yyssp = yyss + yysize - 1;
      yyvsp = yyvs + yysize - 1;


      YYDPRINTF ((stderr, "Stack size increased to %lu\n",
		  (unsigned long int) yystacksize));

      if (yyss + yystacksize - 1 <= yyssp)
	YYABORT;
    }

  YYDPRINTF ((stderr, "Entering state %d\n", yystate));

  goto yybackup;

/*-----------.
| yybackup.  |
`-----------*/
yybackup:

/* Do appropriate processing given the current state.  */
/* Read a look-ahead token if we need one and don't already have one.  */
/* yyresume: */

  /* First try to decide what to do without reference to look-ahead token.  */

  yyn = yypact[yystate];
  if (yyn == YYPACT_NINF)
    goto yydefault;

  /* Not known => get a look-ahead token if don't already have one.  */

  /* YYCHAR is either YYEMPTY or YYEOF or a valid look-ahead symbol.  */
  if (yychar == YYEMPTY)
    {
      YYDPRINTF ((stderr, "Reading a token: "));
      yychar = YYLEX;
    }

  if (yychar <= YYEOF)
    {
      yychar = yytoken = YYEOF;
      YYDPRINTF ((stderr, "Now at end of input.\n"));
    }
  else
    {
      yytoken = YYTRANSLATE (yychar);
      YY_SYMBOL_PRINT ("Next token is", yytoken, &yylval, &yylloc);
    }

  /* If the proper action on seeing token YYTOKEN is to reduce or to
     detect an error, take that action.  */
  yyn += yytoken;
  if (yyn < 0 || YYLAST < yyn || yycheck[yyn] != yytoken)
    goto yydefault;
  yyn = yytable[yyn];
  if (yyn <= 0)
    {
      if (yyn == 0 || yyn == YYTABLE_NINF)
	goto yyerrlab;
      yyn = -yyn;
      goto yyreduce;
    }

  if (yyn == YYFINAL)
    YYACCEPT;

  /* Shift the look-ahead token.  */
  YY_SYMBOL_PRINT ("Shifting", yytoken, &yylval, &yylloc);

  /* Discard the token being shifted unless it is eof.  */
  if (yychar != YYEOF)
    yychar = YYEMPTY;

  *++yyvsp = yylval;


  /* Count tokens shifted since error; after three, turn off error
     status.  */
  if (yyerrstatus)
    yyerrstatus--;

  yystate = yyn;
  goto yynewstate;


/*-----------------------------------------------------------.
| yydefault -- do the default action for the current state.  |
`-----------------------------------------------------------*/
yydefault:
  yyn = yydefact[yystate];
  if (yyn == 0)
    goto yyerrlab;
  goto yyreduce;


/*-----------------------------.
| yyreduce -- Do a reduction.  |
`-----------------------------*/
yyreduce:
  /* yyn is the number of a rule to reduce with.  */
  yylen = yyr2[yyn];

  /* If YYLEN is nonzero, implement the default value of the action:
     `$$ = $1'.

     Otherwise, the following line sets YYVAL to garbage.
     This behavior is undocumented and Bison
     users should not rely upon it.  Assigning to YYVAL
     unconditionally makes the parser a bit smaller, and it avoids a
     GCC warning that YYVAL may be used uninitialized.  */
  yyval = yyvsp[1-yylen];


  YY_REDUCE_PRINT (yyn);
  switch (yyn)
    {
        case 2:
#line 84 "yacc.y"
    {Specf = (yyvsp[0].node_ptr);}
    break;

  case 3:
#line 86 "yacc.y"
    {(yyval.node_ptr) = (yyvsp[0].node_ptr);}
    break;

  case 4:
#line 87 "yacc.y"
    {(yyval.node_ptr) = gen_node('>',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 5:
#line 88 "yacc.y"
    {(yyval.node_ptr) = gen_node('=',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 6:
#line 89 "yacc.y"
    {(yyval.node_ptr) = gen_node('x',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 7:
#line 90 "yacc.y"
    {(yyval.node_ptr) = gen_node('n',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 8:
#line 92 "yacc.y"
    {(yyval.node_ptr) = gen_leaf(mycpy("1"));}
    break;

  case 9:
#line 94 "yacc.y"
    { (yyval.node_ptr) = gen_node('c', gen_node(':', (yyvsp[-4].node_ptr), (yyvsp[-2].node_ptr)), (yyvsp[0].node_ptr)); }
    break;

  case 10:
#line 96 "yacc.y"
    {(yyval.node_ptr) = (yyvsp[0].node_ptr);}
    break;

  case 11:
#line 97 "yacc.y"
    {(yyval.node_ptr) = gen_node('|',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 12:
#line 99 "yacc.y"
    {(yyval.node_ptr) = (yyvsp[0].node_ptr);}
    break;

  case 13:
#line 100 "yacc.y"
    {(yyval.node_ptr) = gen_node('&',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 14:
#line 102 "yacc.y"
    {(yyval.node_ptr) = (yyvsp[0].node_ptr);}
    break;

  case 15:
#line 103 "yacc.y"
    {(yyval.node_ptr) = gen_node('U',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 16:
#line 104 "yacc.y"
    {(yyval.node_ptr) = gen_node('S',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 17:
#line 105 "yacc.y"
    {(yyval.node_ptr) = gen_node('V',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 18:
#line 106 "yacc.y"
    {(yyval.node_ptr) = gen_node('T',(yyvsp[-2].node_ptr),(yyvsp[0].node_ptr));}
    break;

  case 19:
#line 108 "yacc.y"
    {(yyval.node_ptr) = gen_node('!',(yyvsp[0].node_ptr),NULL);}
    break;

  case 20:
#line 109 "yacc.y"
    {(yyval.node_ptr) = gen_node('X',(yyvsp[0].node_ptr),NULL);}
    break;

  case 21:
#line 110 "yacc.y"
    {(yyval.node_ptr) = gen_node('G',(yyvsp[0].node_ptr),NULL);}
    break;

  case 22:
#line 111 "yacc.y"
    {(yyval.node_ptr) = gen_node('F',(yyvsp[0].node_ptr),NULL);}
    break;

  case 23:
#line 112 "yacc.y"
    {(yyval.node_ptr) = gen_node('Y',(yyvsp[0].node_ptr),NULL);}
    break;

  case 24:
#line 113 "yacc.y"
    {(yyval.node_ptr) = gen_node('Z',(yyvsp[0].node_ptr),NULL);}
    break;

  case 25:
#line 114 "yacc.y"
    {(yyval.node_ptr) = gen_node('H',(yyvsp[0].node_ptr),NULL);}
    break;

  case 26:
#line 115 "yacc.y"
    {(yyval.node_ptr) = gen_node('O',(yyvsp[0].node_ptr),NULL);}
    break;

  case 27:
#line 116 "yacc.y"
    {(yyval.node_ptr) = (yyvsp[-1].node_ptr);}
    break;

  case 28:
#line 117 "yacc.y"
    {(yyval.node_ptr) = gen_node('c',(yyvsp[-1].node_ptr),NULL);}
    break;

  case 29:
#line 118 "yacc.y"
    {(yyval.node_ptr) = gen_leaf((yyvsp[0].str_ptr));}
    break;

  case 30:
#line 121 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 31:
#line 122 "yacc.y"
    {(yyval.str_ptr) = mystrconcat4((yyvsp[-3].str_ptr),"[",(yyvsp[-1].str_ptr),"]");}
    break;

  case 32:
#line 123 "yacc.y"
    {(yyval.str_ptr) = mystrconcat3ns((yyvsp[-2].str_ptr),".",(yyvsp[0].str_ptr));}
    break;

  case 33:
#line 124 "yacc.y"
    {(yyval.str_ptr) = mystrconcat3ns((yyvsp[-2].str_ptr),".",(yyvsp[0].str_ptr));}
    break;

  case 34:
#line 127 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 35:
#line 129 "yacc.y"
    { (yyval.str_ptr) = mystrconcat2("+",(yyvsp[0].str_ptr));}
    break;

  case 36:
#line 131 "yacc.y"
    { (yyval.str_ptr) = mystrconcat2("-",(yyvsp[0].str_ptr));}
    break;

  case 37:
#line 134 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 38:
#line 135 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 40:
#line 139 "yacc.y"
    {(yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),",",(yyvsp[0].str_ptr));}
    break;

  case 41:
#line 142 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 42:
#line 143 "yacc.y"
    {(yyval.str_ptr) = (yyvsp[0].str_ptr);}
    break;

  case 43:
#line 144 "yacc.y"
    {(yyval.str_ptr) = mystrconcat3("(",(yyvsp[-1].str_ptr),")");}
    break;

  case 44:
#line 145 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"+",(yyvsp[0].str_ptr)); }
    break;

  case 45:
#line 146 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"-",(yyvsp[0].str_ptr)); }
    break;

  case 46:
#line 147 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"*",(yyvsp[0].str_ptr)); }
    break;

  case 47:
#line 148 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"/",(yyvsp[0].str_ptr)); }
    break;

  case 48:
#line 149 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"mod",(yyvsp[0].str_ptr)); }
    break;

  case 49:
#line 150 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"=",(yyvsp[0].str_ptr)); }
    break;

  case 50:
#line 151 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"!=",(yyvsp[0].str_ptr)); }
    break;

  case 51:
#line 152 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"<",(yyvsp[0].str_ptr)); }
    break;

  case 52:
#line 153 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),">",(yyvsp[0].str_ptr)); }
    break;

  case 53:
#line 154 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"<=",(yyvsp[0].str_ptr)); }
    break;

  case 54:
#line 155 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),">=",(yyvsp[0].str_ptr)); }
    break;

  case 55:
#line 156 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3("{",(yyvsp[-1].str_ptr),"}"); }
    break;

  case 56:
#line 157 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"..",(yyvsp[0].str_ptr)); }
    break;

  case 57:
#line 158 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"union",(yyvsp[0].str_ptr)); }
    break;

  case 58:
#line 159 "yacc.y"
    { (yyval.str_ptr) = mystrconcat3((yyvsp[-2].str_ptr),"in",(yyvsp[0].str_ptr)); }
    break;


      default: break;
    }

/* Line 1126 of yacc.c.  */
#line 1570 "parser.c"

  yyvsp -= yylen;
  yyssp -= yylen;


  YY_STACK_PRINT (yyss, yyssp);

  *++yyvsp = yyval;


  /* Now `shift' the result of the reduction.  Determine what state
     that goes to, based on the state we popped back to and the rule
     number reduced by.  */

  yyn = yyr1[yyn];

  yystate = yypgoto[yyn - YYNTOKENS] + *yyssp;
  if (0 <= yystate && yystate <= YYLAST && yycheck[yystate] == *yyssp)
    yystate = yytable[yystate];
  else
    yystate = yydefgoto[yyn - YYNTOKENS];

  goto yynewstate;


/*------------------------------------.
| yyerrlab -- here on detecting error |
`------------------------------------*/
yyerrlab:
  /* If not already recovering from an error, report this error.  */
  if (!yyerrstatus)
    {
      ++yynerrs;
#if YYERROR_VERBOSE
      yyn = yypact[yystate];

      if (YYPACT_NINF < yyn && yyn < YYLAST)
	{
	  int yytype = YYTRANSLATE (yychar);
	  YYSIZE_T yysize0 = yytnamerr (0, yytname[yytype]);
	  YYSIZE_T yysize = yysize0;
	  YYSIZE_T yysize1;
	  int yysize_overflow = 0;
	  char *yymsg = 0;
#	  define YYERROR_VERBOSE_ARGS_MAXIMUM 5
	  char const *yyarg[YYERROR_VERBOSE_ARGS_MAXIMUM];
	  int yyx;

#if 0
	  /* This is so xgettext sees the translatable formats that are
	     constructed on the fly.  */
	  YY_("syntax error, unexpected %s");
	  YY_("syntax error, unexpected %s, expecting %s");
	  YY_("syntax error, unexpected %s, expecting %s or %s");
	  YY_("syntax error, unexpected %s, expecting %s or %s or %s");
	  YY_("syntax error, unexpected %s, expecting %s or %s or %s or %s");
#endif
	  char *yyfmt;
	  char const *yyf;
	  static char const yyunexpected[] = "syntax error, unexpected %s";
	  static char const yyexpecting[] = ", expecting %s";
	  static char const yyor[] = " or %s";
	  char yyformat[sizeof yyunexpected
			+ sizeof yyexpecting - 1
			+ ((YYERROR_VERBOSE_ARGS_MAXIMUM - 2)
			   * (sizeof yyor - 1))];
	  char const *yyprefix = yyexpecting;

	  /* Start YYX at -YYN if negative to avoid negative indexes in
	     YYCHECK.  */
	  int yyxbegin = yyn < 0 ? -yyn : 0;

	  /* Stay within bounds of both yycheck and yytname.  */
	  int yychecklim = YYLAST - yyn;
	  int yyxend = yychecklim < YYNTOKENS ? yychecklim : YYNTOKENS;
	  int yycount = 1;

	  yyarg[0] = yytname[yytype];
	  yyfmt = yystpcpy (yyformat, yyunexpected);

	  for (yyx = yyxbegin; yyx < yyxend; ++yyx)
	    if (yycheck[yyx + yyn] == yyx && yyx != YYTERROR)
	      {
		if (yycount == YYERROR_VERBOSE_ARGS_MAXIMUM)
		  {
		    yycount = 1;
		    yysize = yysize0;
		    yyformat[sizeof yyunexpected - 1] = '\0';
		    break;
		  }
		yyarg[yycount++] = yytname[yyx];
		yysize1 = yysize + yytnamerr (0, yytname[yyx]);
		yysize_overflow |= yysize1 < yysize;
		yysize = yysize1;
		yyfmt = yystpcpy (yyfmt, yyprefix);
		yyprefix = yyor;
	      }

	  yyf = YY_(yyformat);
	  yysize1 = yysize + yystrlen (yyf);
	  yysize_overflow |= yysize1 < yysize;
	  yysize = yysize1;

	  if (!yysize_overflow && yysize <= YYSTACK_ALLOC_MAXIMUM)
	    yymsg = (char *) YYSTACK_ALLOC (yysize);
	  if (yymsg)
	    {
	      /* Avoid sprintf, as that infringes on the user's name space.
		 Don't have undefined behavior even if the translation
		 produced a string with the wrong number of "%s"s.  */
	      char *yyp = yymsg;
	      int yyi = 0;
	      while ((*yyp = *yyf))
		{
		  if (*yyp == '%' && yyf[1] == 's' && yyi < yycount)
		    {
		      yyp += yytnamerr (yyp, yyarg[yyi++]);
		      yyf += 2;
		    }
		  else
		    {
		      yyp++;
		      yyf++;
		    }
		}
	      yyerror (yymsg);
	      YYSTACK_FREE (yymsg);
	    }
	  else
	    {
	      yyerror (YY_("syntax error"));
	      goto yyexhaustedlab;
	    }
	}
      else
#endif /* YYERROR_VERBOSE */
	yyerror (YY_("syntax error"));
    }



  if (yyerrstatus == 3)
    {
      /* If just tried and failed to reuse look-ahead token after an
	 error, discard it.  */

      if (yychar <= YYEOF)
        {
	  /* Return failure if at end of input.  */
	  if (yychar == YYEOF)
	    YYABORT;
        }
      else
	{
	  yydestruct ("Error: discarding", yytoken, &yylval);
	  yychar = YYEMPTY;
	}
    }

  /* Else will try to reuse look-ahead token after shifting the error
     token.  */
  goto yyerrlab1;


/*---------------------------------------------------.
| yyerrorlab -- error raised explicitly by YYERROR.  |
`---------------------------------------------------*/
yyerrorlab:

  /* Pacify compilers like GCC when the user code never invokes
     YYERROR and the label yyerrorlab therefore never appears in user
     code.  */
  if (0)
     goto yyerrorlab;

yyvsp -= yylen;
  yyssp -= yylen;
  yystate = *yyssp;
  goto yyerrlab1;


/*-------------------------------------------------------------.
| yyerrlab1 -- common code for both syntax error and YYERROR.  |
`-------------------------------------------------------------*/
yyerrlab1:
  yyerrstatus = 3;	/* Each real token shifted decrements this.  */

  for (;;)
    {
      yyn = yypact[yystate];
      if (yyn != YYPACT_NINF)
	{
	  yyn += YYTERROR;
	  if (0 <= yyn && yyn <= YYLAST && yycheck[yyn] == YYTERROR)
	    {
	      yyn = yytable[yyn];
	      if (0 < yyn)
		break;
	    }
	}

      /* Pop the current state because it cannot handle the error token.  */
      if (yyssp == yyss)
	YYABORT;


      yydestruct ("Error: popping", yystos[yystate], yyvsp);
      YYPOPSTACK;
      yystate = *yyssp;
      YY_STACK_PRINT (yyss, yyssp);
    }

  if (yyn == YYFINAL)
    YYACCEPT;

  *++yyvsp = yylval;


  /* Shift the error token. */
  YY_SYMBOL_PRINT ("Shifting", yystos[yyn], yyvsp, yylsp);

  yystate = yyn;
  goto yynewstate;


/*-------------------------------------.
| yyacceptlab -- YYACCEPT comes here.  |
`-------------------------------------*/
yyacceptlab:
  yyresult = 0;
  goto yyreturn;

/*-----------------------------------.
| yyabortlab -- YYABORT comes here.  |
`-----------------------------------*/
yyabortlab:
  yyresult = 1;
  goto yyreturn;

#ifndef yyoverflow
/*-------------------------------------------------.
| yyexhaustedlab -- memory exhaustion comes here.  |
`-------------------------------------------------*/
yyexhaustedlab:
  yyerror (YY_("memory exhausted"));
  yyresult = 2;
  /* Fall through.  */
#endif

yyreturn:
  if (yychar != YYEOF && yychar != YYEMPTY)
     yydestruct ("Cleanup: discarding lookahead",
		 yytoken, &yylval);
  while (yyssp != yyss)
    {
      yydestruct ("Cleanup: popping",
		  yystos[*yyssp], yyvsp);
      YYPOPSTACK;
    }
#ifndef yyoverflow
  if (yyss != yyssa)
    YYSTACK_FREE (yyss);
#endif
  return yyresult;
}


#line 162 "yacc.y"

#if 0
#include "lex.yy.c"
#endif
char *mystrconcat2(char *s1, char *s2)
{
  char *ret;
  int len;
  len = strlen(s1);
  len += strlen(s2);
  ret = (char *)malloc(sizeof(char)*(len+1));
  strcpy(ret,s1);
  strcat(ret,s2);
  return(ret);
}

char *mystrconcat3(char *s1, char *s2, char *s3)
{
  char *ret;
  int len;
  len = strlen(s1);
  len += strlen(s2);
  len += strlen(s3);
  ret = (char*)malloc(sizeof(char)*(len+3));
  strcpy(ret,s1);
  strcat(ret," ");
  strcat(ret,s2);
  strcat(ret," ");
  strcat(ret,s3);
  return(ret);
}

char *mystrconcat3ns(char *s1, char *s2, char *s3)
{
  char *ret;
  int len;
  len = strlen(s1);
  len += strlen(s2);
  len += strlen(s3);
  ret = (char*)malloc(sizeof(char)*(len+1));
  strcpy(ret,s1);
  strcat(ret,s2);
  strcat(ret,s3);
  return(ret);
}

char *mystrconcat4(char *s1, char *s2, char *s3, char *s4)
{
  char *ret;
  int len;
  len = strlen(s1);
  len += strlen(s2);
  len += strlen(s3);
  len += strlen(s4);
  ret = (char*)malloc(sizeof(char)*(len+1));
  strcpy(ret,s1);
  strcat(ret,s2);
  strcat(ret,s3);
  strcat(ret,s4);
  return(ret);
}

node *mymalloc_node(void)
{
  node *ret;
  ret = (node *)Mymalloc(sizeof(node));
  ret -> str = (char *)NULL;
  ret -> op = (char)NULL;
  ret -> el = (char *)NULL;
  ret -> pel = (char *)NULL;
  ret -> flag = 0;
  ret -> left = (node *)NULL;
  ret -> right = (node *)NULL;
  return(ret);
}

node *gen_node(char op, node *left, node *right)
{
  node *ret;
  ret = mymalloc_node();
  ret -> op = op;
  ret -> left = left;
  ret -> right = right;
  return(ret);
}

node *gen_leaf(char *str)
{
  node *ret;
  ret = mymalloc_node();
  ret -> op = 'l';
  ret -> str = mystrconcat3("(",str,")");
  return (ret);
}

char *mycpy(char *text)
{
  char *cptr;
  cptr = (char *) Mymalloc(strlen(text) + 1);
  /*  printf("string = %s, length = %d\n", text,strlen(text)); */
  strcpy(cptr, text);
  return(cptr);
}

void yyerror(char *msg)
{
  (void) fprintf(stderr, "%s\n", msg);
  (void) fprintf(stderr, "%s : Line %d\n", yytext, get_linenumber());
  /* exit(1); */
}

int yywrap(void)
{
  return(1);
}

