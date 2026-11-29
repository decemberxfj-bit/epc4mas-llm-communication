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
     CONSTRAINT = 258,
     RESET = 259,
     EVAL = 260,
     STEP = 261,
     LET = 262,
     GOTO = 263,
     MAXU = 264,
     MINU = 265,
     ABU = 266,
     EBU = 267,
     AU = 268,
     EU = 269,
     CONTEXT = 270,
     LAMBDA = 271,
     MODTYPE = 272,
     PROCESS = 273,
     MODULE = 274,
     ASYNC = 275,
     ECKLSPEC = 276,
     COMPUTE = 277,
     LTLSPEC = 278,
     SPEC = 279,
     FORMAT = 280,
     INVAR = 281,
     TRANS = 282,
     INIT = 283,
     DEFINE = 284,
     IVAR = 285,
     VAR = 286,
     JUSTICE = 287,
     COMPASSION = 288,
     FAIRNESS = 289,
     INVARSPEC = 290,
     IMPLEMENTS = 291,
     OUTPUT = 292,
     INPUT = 293,
     ASSIGN = 294,
     CONSTANT = 295,
     ISA = 296,
     BDD = 297,
     OVER = 298,
     CONS = 299,
     SCALAR = 300,
     OF = 301,
     ARRAY = 302,
     BOOLEAN = 303,
     RRCB = 304,
     LLCB = 305,
     RCB = 306,
     LCB = 307,
     RB = 308,
     LB = 309,
     RP = 310,
     LP = 311,
     SEMI = 312,
     ATLINE = 313,
     TWODOTS = 314,
     EQDEF = 315,
     TRUEEXP = 316,
     FALSEEXP = 317,
     SIGMA = 318,
     SELF = 319,
     APROPOS = 320,
     COLON = 321,
     ESAC = 322,
     CASE = 323,
     IFTHENELSE = 324,
     ELSE = 325,
     THEN = 326,
     IF = 327,
     ECKLWFF = 328,
     COMPWFF = 329,
     CTLWFF = 330,
     LTLWFF = 331,
     SIMPWFF = 332,
     INCONTEXT = 333,
     ATOM = 334,
     NUMBER = 335,
     QUOTE = 336,
     DL_ATOM = 337,
     COMMA = 338,
     IMPLIES = 339,
     IFF = 340,
     XNOR = 341,
     XOR = 342,
     OR = 343,
     AND = 344,
     NOT = 345,
     INTEND = 346,
     DESIRE = 347,
     BELIEVE = 348,
     CKNOW = 349,
     KNOW = 350,
     MMAX = 351,
     MMIN = 352,
     BUNTIL = 353,
     ABG = 354,
     ABF = 355,
     EBG = 356,
     EBF = 357,
     RELEASES = 358,
     TRIGGERED = 359,
     UNTIL = 360,
     SINCE = 361,
     AA = 362,
     EE = 363,
     AG = 364,
     EG = 365,
     AF = 366,
     EF = 367,
     AX = 368,
     EX = 369,
     OP_FUTURE = 370,
     OP_GLOBAL = 371,
     OP_NEXT = 372,
     OP_ONCE = 373,
     OP_HISTORICAL = 374,
     OP_NOTPRECNOT = 375,
     OP_PREC = 376,
     EPATH = 377,
     APATH = 378,
     GE = 379,
     LE = 380,
     GT = 381,
     LT = 382,
     NOTEQUAL = 383,
     EQUAL = 384,
     UNION = 385,
     SETIN = 386,
     MOD = 387,
     MINUS = 388,
     PLUS = 389,
     DIVIDE = 390,
     TIMES = 391,
     UMINUS = 392,
     SMALLINIT = 393,
     NEXT = 394,
     DOT = 395
   };
#endif
/* Tokens.  */
#define CONSTRAINT 258
#define RESET 259
#define EVAL 260
#define STEP 261
#define LET 262
#define GOTO 263
#define MAXU 264
#define MINU 265
#define ABU 266
#define EBU 267
#define AU 268
#define EU 269
#define CONTEXT 270
#define LAMBDA 271
#define MODTYPE 272
#define PROCESS 273
#define MODULE 274
#define ASYNC 275
#define ECKLSPEC 276
#define COMPUTE 277
#define LTLSPEC 278
#define SPEC 279
#define FORMAT 280
#define INVAR 281
#define TRANS 282
#define INIT 283
#define DEFINE 284
#define IVAR 285
#define VAR 286
#define JUSTICE 287
#define COMPASSION 288
#define FAIRNESS 289
#define INVARSPEC 290
#define IMPLEMENTS 291
#define OUTPUT 292
#define INPUT 293
#define ASSIGN 294
#define CONSTANT 295
#define ISA 296
#define BDD 297
#define OVER 298
#define CONS 299
#define SCALAR 300
#define OF 301
#define ARRAY 302
#define BOOLEAN 303
#define RRCB 304
#define LLCB 305
#define RCB 306
#define LCB 307
#define RB 308
#define LB 309
#define RP 310
#define LP 311
#define SEMI 312
#define ATLINE 313
#define TWODOTS 314
#define EQDEF 315
#define TRUEEXP 316
#define FALSEEXP 317
#define SIGMA 318
#define SELF 319
#define APROPOS 320
#define COLON 321
#define ESAC 322
#define CASE 323
#define IFTHENELSE 324
#define ELSE 325
#define THEN 326
#define IF 327
#define ECKLWFF 328
#define COMPWFF 329
#define CTLWFF 330
#define LTLWFF 331
#define SIMPWFF 332
#define INCONTEXT 333
#define ATOM 334
#define NUMBER 335
#define QUOTE 336
#define DL_ATOM 337
#define COMMA 338
#define IMPLIES 339
#define IFF 340
#define XNOR 341
#define XOR 342
#define OR 343
#define AND 344
#define NOT 345
#define INTEND 346
#define DESIRE 347
#define BELIEVE 348
#define CKNOW 349
#define KNOW 350
#define MMAX 351
#define MMIN 352
#define BUNTIL 353
#define ABG 354
#define ABF 355
#define EBG 356
#define EBF 357
#define RELEASES 358
#define TRIGGERED 359
#define UNTIL 360
#define SINCE 361
#define AA 362
#define EE 363
#define AG 364
#define EG 365
#define AF 366
#define EF 367
#define AX 368
#define EX 369
#define OP_FUTURE 370
#define OP_GLOBAL 371
#define OP_NEXT 372
#define OP_ONCE 373
#define OP_HISTORICAL 374
#define OP_NOTPRECNOT 375
#define OP_PREC 376
#define EPATH 377
#define APATH 378
#define GE 379
#define LE 380
#define GT 381
#define LT 382
#define NOTEQUAL 383
#define EQUAL 384
#define UNION 385
#define SETIN 386
#define MOD 387
#define MINUS 388
#define PLUS 389
#define DIVIDE 390
#define TIMES 391
#define UMINUS 392
#define SMALLINIT 393
#define NEXT 394
#define DOT 395




/* Copy the first part of user declarations.  */
#line 1 "./src/parser/grammar.y"

/**CFile***********************************************************************

  FileName    [grammar.y]

  PackageName [parser]

  Synopsis    [Yacc for NuSMV input language parser]

  SeeAlso     [input.lex]

  Author      [Marco Roveri]

  Copyright   [
  This file is part of the ``parser'' package of NuSMV version 2. 
  Copyright (C) 1998-2001 by CMU and ITC-irst. 

  NuSMV version 2 is free software; you can redistribute it and/or 
  modify it under the terms of the GNU Lesser General Public 
  License as published by the Free Software Foundation; either 
  version 2 of the License, or (at your option) any later version.

  NuSMV version 2 is distributed in the hope that it will be useful, 
  but WITHOUT ANY WARRANTY; without even the implied warranty of 
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU 
  Lesser General Public License for more details.

  You should have received a copy of the GNU Lesser General Public 
  License along with this library; if not, write to the Free Software 
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307  USA.

  For more information of NuSMV see <http://nusmv.irst.itc.it>
  or email to <nusmv-users@irst.itc.it>.
  Please report bugs to <nusmv-users@irst.itc.it>.

  To contact the NuSMV development board, email to <nusmv@irst.itc.it>. ]

******************************************************************************/

#include <setjmp.h>
#include <malloc.h>
#include "util.h"
#include "utils.h"
#include "node.h"
#include "opt.h"
#include "parserInt.h"

static char rcsid[] UTIL_UNUSED = "$Id: grammar.y,v 1.19 2002/06/18 09:22:02 nusmv Exp $";

node_ptr parse_tree;
node_ptr parse_tree_int;
int parse_command_flag;

extern FILE * nusmv_stderr;
    
void yyerror(char *s);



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
#line 66 "./src/parser/grammar.y"
typedef union YYSTYPE {
  node_ptr node;
} YYSTYPE;
/* Line 191 of yacc.c.  */
#line 428 "obj/grammar.c"
# define yystype YYSTYPE /* obsolescent; will be withdrawn */
# define YYSTYPE_IS_DECLARED 1
# define YYSTYPE_IS_TRIVIAL 1
#endif



/* Copy the second part of user declarations.  */


/* Line 219 of yacc.c.  */
#line 440 "obj/grammar.c"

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
#define YYFINAL  4
/* YYLAST -- Last index in YYTABLE.  */
#define YYLAST   2980

/* YYNTOKENS -- Number of terminals. */
#define YYNTOKENS  141
/* YYNNTS -- Number of nonterminals. */
#define YYNNTS  88
/* YYNRULES -- Number of rules. */
#define YYNRULES  355
/* YYNRULES -- Number of states. */
#define YYNSTATES  726

/* YYTRANSLATE(YYLEX) -- Bison symbol number corresponding to YYLEX.  */
#define YYUNDEFTOK  2
#define YYMAXUTOK   395

#define YYTRANSLATE(YYX)						\
  ((unsigned int) (YYX) <= YYMAXUTOK ? yytranslate[YYX] : YYUNDEFTOK)

/* YYTRANSLATE[YYLEX] -- Bison symbol number corresponding to YYLEX.  */
static const unsigned char yytranslate[] =
{
       0,     2,     2,     2,     2,     2,     2,     2,     2,     2,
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
      35,    36,    37,    38,    39,    40,    41,    42,    43,    44,
      45,    46,    47,    48,    49,    50,    51,    52,    53,    54,
      55,    56,    57,    58,    59,    60,    61,    62,    63,    64,
      65,    66,    67,    68,    69,    70,    71,    72,    73,    74,
      75,    76,    77,    78,    79,    80,    81,    82,    83,    84,
      85,    86,    87,    88,    89,    90,    91,    92,    93,    94,
      95,    96,    97,    98,    99,   100,   101,   102,   103,   104,
     105,   106,   107,   108,   109,   110,   111,   112,   113,   114,
     115,   116,   117,   118,   119,   120,   121,   122,   123,   124,
     125,   126,   127,   128,   129,   130,   131,   132,   133,   134,
     135,   136,   137,   138,   139,   140
};

#if YYDEBUG
/* YYPRHS[YYN] -- Index of the first RHS symbol of rule number YYN in
   YYRHS.  */
static const unsigned short int yyprhs[] =
{
       0,     0,     3,     4,     7,     8,    11,    13,    16,    20,
      22,    26,    31,    33,    37,    38,    41,    43,    45,    47,
      49,    51,    53,    55,    57,    59,    61,    63,    65,    67,
      69,    71,    73,    75,    77,    79,    82,    83,    85,    88,
      91,    92,    98,    99,   105,   107,   109,   113,   118,   120,
     123,   125,   127,   131,   136,   138,   142,   144,   146,   148,
     150,   154,   156,   159,   162,   164,   168,   173,   175,   178,
     179,   182,   187,   195,   203,   205,   207,   211,   216,   220,
     222,   226,   228,   232,   234,   237,   238,   244,   246,   250,
     252,   256,   258,   262,   268,   272,   276,   280,   284,   288,
     295,   302,   304,   308,   312,   317,   319,   321,   325,   329,
     334,   336,   340,   342,   344,   346,   348,   350,   354,   358,
     362,   366,   370,   374,   378,   381,   385,   389,   393,   397,
     401,   405,   409,   413,   417,   421,   425,   429,   433,   437,
     441,   449,   451,   455,   456,   462,   464,   466,   468,   470,
     472,   477,   481,   485,   489,   493,   497,   501,   505,   508,
     512,   516,   520,   524,   528,   532,   536,   540,   544,   548,
     552,   556,   560,   564,   568,   576,   578,   582,   583,   589,
     591,   593,   595,   597,   599,   603,   607,   611,   615,   619,
     623,   627,   630,   634,   638,   642,   646,   650,   654,   658,
     662,   666,   670,   674,   678,   682,   686,   690,   693,   696,
     699,   702,   705,   708,   715,   722,   730,   738,   742,   746,
     750,   754,   758,   762,   764,   768,   769,   775,   777,   781,
     785,   789,   793,   795,   799,   801,   805,   807,   811,   815,
     819,   823,   826,   829,   832,   835,   838,   841,   844,   847,
     851,   855,   857,   858,   864,   866,   868,   870,   872,   874,
     878,   882,   886,   890,   894,   898,   902,   906,   910,   914,
     918,   922,   926,   930,   934,   936,   940,   942,   946,   950,
     954,   958,   960,   964,   966,   970,   972,   976,   980,   984,
     988,   992,   996,  1000,  1002,  1006,  1009,  1012,  1015,  1018,
    1021,  1024,  1028,  1032,  1034,  1035,  1041,  1043,  1045,  1047,
    1049,  1051,  1055,  1059,  1063,  1067,  1071,  1075,  1079,  1083,
    1087,  1091,  1095,  1099,  1103,  1107,  1111,  1113,  1117,  1120,
    1123,  1127,  1129,  1133,  1135,  1138,  1140,  1144,  1150,  1154,
    1158,  1162,  1166,  1170,  1174,  1180,  1184,  1190,  1194,  1200,
    1204,  1210,  1214,  1220,  1222,  1226
};

/* YYRHS -- A `-1'-separated list of the rules' RHS. */
static const short int yyrhs[] =
{
     142,     0,    -1,    -1,   143,   145,    -1,    -1,   144,   225,
      -1,   146,    -1,   145,   146,    -1,    19,   147,   149,    -1,
      79,    -1,    79,    56,    55,    -1,    79,    56,   148,    55,
      -1,    79,    -1,   148,    83,    79,    -1,    -1,   149,   150,
      -1,   151,    -1,   153,    -1,   154,    -1,   165,    -1,   170,
      -1,   172,    -1,   174,    -1,   176,    -1,   179,    -1,   181,
      -1,   183,    -1,   188,    -1,   185,    -1,   186,    -1,   187,
      -1,   189,    -1,   221,    -1,   222,    -1,   223,    -1,    41,
      79,    -1,    -1,    57,    -1,    31,   155,    -1,    30,   156,
      -1,    -1,   155,   191,    66,   157,    57,    -1,    -1,   156,
     191,    66,   158,    57,    -1,    48,    -1,   161,    -1,    52,
     159,    51,    -1,    47,   161,    46,   157,    -1,   163,    -1,
      18,   163,    -1,    48,    -1,   161,    -1,    52,   159,    51,
      -1,    47,   161,    46,   158,    -1,   160,    -1,   159,    83,
     160,    -1,    79,    -1,   162,    -1,    62,    -1,    61,    -1,
     162,    59,   162,    -1,    80,    -1,   134,    80,    -1,   133,
      80,    -1,    79,    -1,    79,    56,    55,    -1,    79,    56,
     164,    55,    -1,   193,    -1,    39,   166,    -1,    -1,   166,
     167,    -1,   192,    60,   194,    57,    -1,   138,    56,   192,
      55,    60,   194,    57,    -1,   139,    56,   192,    55,    60,
     168,    57,    -1,   197,    -1,    79,    -1,   169,   140,    79,
      -1,   169,    54,   194,    53,    -1,    28,   171,   152,    -1,
     194,    -1,    26,   173,   152,    -1,   194,    -1,    27,   175,
     152,    -1,   197,    -1,    29,   177,    -1,    -1,   177,   191,
      60,   178,    57,    -1,   197,    -1,    34,   180,   152,    -1,
     194,    -1,    32,   182,   152,    -1,   194,    -1,    33,   184,
     152,    -1,    56,   194,    83,   194,    55,    -1,    24,   200,
     152,    -1,    23,   203,   152,    -1,    21,   211,   152,    -1,
      35,   173,   152,    -1,    22,   190,   152,    -1,    97,    54,
     200,    83,   200,    53,    -1,    96,    54,   200,    83,   200,
      53,    -1,    79,    -1,   191,   140,    79,    -1,   191,   140,
      80,    -1,   191,    54,   194,    53,    -1,    79,    -1,    64,
      -1,   192,   140,    79,    -1,   192,   140,    80,    -1,   192,
      54,   194,    53,    -1,   194,    -1,   193,    83,   194,    -1,
     192,    -1,   162,    -1,   161,    -1,    62,    -1,    61,    -1,
      56,   194,    55,    -1,   194,    84,   194,    -1,   194,    85,
     194,    -1,   194,    88,   194,    -1,   194,    87,   194,    -1,
     194,    86,   194,    -1,   194,    89,   194,    -1,    90,   194,
      -1,   194,   134,   194,    -1,   194,   133,   194,    -1,   194,
     136,   194,    -1,   194,   135,   194,    -1,   194,   132,   194,
      -1,   194,   129,   194,    -1,   194,   128,   194,    -1,   194,
     127,   194,    -1,   194,   126,   194,    -1,   194,   125,   194,
      -1,   194,   124,   194,    -1,    52,   195,    51,    -1,   194,
     130,   194,    -1,   194,   131,   194,    -1,    68,   196,    67,
      -1,    63,    54,    79,   129,   161,    53,   194,    -1,   194,
      -1,   195,    83,   194,    -1,    -1,   194,    66,   194,    57,
     196,    -1,   192,    -1,   162,    -1,   161,    -1,    62,    -1,
      61,    -1,   139,    56,   194,    55,    -1,    56,   197,    55,
      -1,   197,    84,   197,    -1,   197,    85,   197,    -1,   197,
      88,   197,    -1,   197,    87,   197,    -1,   197,    86,   197,
      -1,   197,    89,   197,    -1,    90,   197,    -1,   197,   134,
     197,    -1,   197,   133,   197,    -1,   197,   136,   197,    -1,
     197,   135,   197,    -1,   197,   132,   197,    -1,   197,   129,
     197,    -1,   197,   128,   197,    -1,   197,   127,   197,    -1,
     197,   126,   197,    -1,   197,   125,   197,    -1,   197,   124,
     197,    -1,    52,   198,    51,    -1,   197,   130,   197,    -1,
     197,   131,   197,    -1,    68,   199,    67,    -1,    63,    54,
      79,   129,   161,    53,   197,    -1,   197,    -1,   198,    83,
     197,    -1,    -1,   197,    66,   197,    57,   199,    -1,   192,
      -1,   162,    -1,   161,    -1,    62,    -1,    61,    -1,    56,
     200,    55,    -1,   200,    84,   200,    -1,   200,    85,   200,
      -1,   200,    88,   200,    -1,   200,    87,   200,    -1,   200,
      86,   200,    -1,   200,    89,   200,    -1,    90,   200,    -1,
     200,   134,   200,    -1,   200,   133,   200,    -1,   200,   136,
     200,    -1,   200,   135,   200,    -1,   200,   132,   200,    -1,
     200,   129,   200,    -1,   200,   128,   200,    -1,   200,   127,
     200,    -1,   200,   126,   200,    -1,   200,   125,   200,    -1,
     200,   124,   200,    -1,    52,   201,    51,    -1,   200,   130,
     200,    -1,   200,   131,   200,    -1,    68,   202,    67,    -1,
     114,   200,    -1,   113,   200,    -1,   112,   200,    -1,   111,
     200,    -1,   110,   200,    -1,   109,   200,    -1,   107,    54,
     200,   105,   200,    53,    -1,   108,    54,   200,   105,   200,
      53,    -1,   107,    54,   200,    98,   161,   200,    53,    -1,
     108,    54,   200,    98,   161,   200,    53,    -1,   102,   161,
     200,    -1,   100,   161,   200,    -1,   101,   161,   200,    -1,
      99,   161,   200,    -1,   192,    95,   200,    -1,   215,    94,
     200,    -1,   200,    -1,   201,    83,   200,    -1,    -1,   200,
      66,   200,    57,   202,    -1,   204,    -1,   204,    84,   203,
      -1,   204,    85,   204,    -1,   204,    87,   204,    -1,   204,
      86,   204,    -1,   205,    -1,   204,    88,   205,    -1,   206,
      -1,   205,    89,   206,    -1,   207,    -1,   206,   105,   207,
      -1,   206,   106,   207,    -1,   206,   103,   207,    -1,   206,
     104,   207,    -1,    90,   207,    -1,   117,   207,    -1,   121,
     207,    -1,   120,   207,    -1,   116,   207,    -1,   119,   207,
      -1,   115,   207,    -1,   118,   207,    -1,    56,   203,    55,
      -1,    68,   208,    67,    -1,   209,    -1,    -1,   203,    66,
     203,    57,   208,    -1,   192,    -1,   162,    -1,   161,    -1,
      62,    -1,    61,    -1,    56,   209,    55,    -1,   209,   134,
     209,    -1,   209,   133,   209,    -1,   209,   136,   209,    -1,
     209,   135,   209,    -1,   209,   132,   209,    -1,   209,   129,
     209,    -1,   209,   128,   209,    -1,   209,   127,   209,    -1,
     209,   126,   209,    -1,   209,   125,   209,    -1,   209,   124,
     209,    -1,    52,   210,    51,    -1,   209,   130,   209,    -1,
     209,   131,   209,    -1,   203,    -1,   210,    83,   203,    -1,
     212,    -1,   212,    84,   211,    -1,   212,    85,   212,    -1,
     212,    87,   212,    -1,   212,    86,   212,    -1,   213,    -1,
     212,    88,   213,    -1,   214,    -1,   213,    89,   214,    -1,
     217,    -1,   214,   105,   217,    -1,   192,    95,   217,    -1,
     215,    94,   217,    -1,   192,    93,   217,    -1,   192,    92,
     217,    -1,   192,    91,   217,    -1,    56,   216,    55,    -1,
     192,    -1,   192,    83,   216,    -1,    90,   217,    -1,   117,
     217,    -1,   116,   217,    -1,   115,   217,    -1,   108,   217,
      -1,   107,   217,    -1,    56,   211,    55,    -1,    68,   218,
      67,    -1,   219,    -1,    -1,   211,    66,   211,    57,   218,
      -1,   192,    -1,   162,    -1,   161,    -1,    62,    -1,    61,
      -1,    56,   219,    55,    -1,   219,   134,   219,    -1,   219,
     133,   219,    -1,   219,   136,   219,    -1,   219,   135,   219,
      -1,   219,   132,   219,    -1,   219,   129,   219,    -1,   219,
     128,   219,    -1,   219,   127,   219,    -1,   219,   126,   219,
      -1,   219,   125,   219,    -1,   219,   124,   219,    -1,    52,
     220,    51,    -1,   219,   130,   219,    -1,   219,   131,   219,
      -1,   211,    -1,   220,    83,   211,    -1,    36,    79,    -1,
      38,   155,    -1,    37,   224,    57,    -1,   192,    -1,   224,
      83,   192,    -1,   226,    -1,     1,    57,    -1,     1,    -1,
       8,   228,    57,    -1,     7,   192,    60,   194,    57,    -1,
       5,   200,    57,    -1,    28,   171,    57,    -1,    34,   180,
      57,    -1,    27,   175,    57,    -1,     3,   194,    57,    -1,
      77,   194,    57,    -1,    77,   194,    78,   169,    57,    -1,
      75,   200,    57,    -1,    75,   200,    78,   169,    57,    -1,
      76,   203,    57,    -1,    76,   203,    78,   169,    57,    -1,
      73,   211,    57,    -1,    73,   211,    78,   169,    57,    -1,
      74,   190,    57,    -1,    74,   190,    78,   169,    57,    -1,
      80,    -1,   228,   140,    80,    -1,   227,   140,    80,    -1
};

/* YYRLINE[YYN] -- source line where rule number YYN was defined.  */
static const unsigned short int yyrline[] =
{
       0,   152,   152,   152,   159,   159,   172,   173,   175,   177,
     178,   179,   181,   182,   187,   188,   190,   191,   192,   193,
     194,   195,   196,   197,   198,   199,   200,   201,   202,   203,
     204,   205,   206,   207,   208,   212,   216,   216,   223,   225,
     227,   228,   230,   231,   233,   234,   235,   236,   237,   238,
     240,   241,   242,   243,   245,   246,   248,   249,   250,   251,
     253,   255,   256,   257,   259,   260,   261,   263,   267,   269,
     270,   272,   274,   276,   279,   282,   283,   284,   288,   290,
     292,   294,   296,   298,   302,   304,   305,   307,   311,   313,
     316,   318,   321,   323,   327,   330,   333,   336,   339,   341,
     342,   350,   351,   352,   353,   355,   356,   357,   358,   359,
     364,   365,   367,   368,   369,   370,   371,   372,   373,   374,
     375,   376,   377,   378,   379,   380,   381,   382,   383,   384,
     385,   386,   387,   388,   389,   390,   391,   392,   393,   394,
     395,   398,   399,   401,   402,   411,   412,   413,   414,   415,
     418,   419,   420,   421,   422,   423,   424,   425,   426,   427,
     428,   429,   430,   431,   432,   433,   434,   435,   436,   437,
     438,   439,   440,   441,   442,   445,   446,   448,   449,   463,
     464,   465,   466,   467,   468,   469,   470,   471,   472,   473,
     474,   475,   476,   477,   478,   479,   480,   481,   482,   483,
     484,   485,   486,   487,   488,   489,   490,   493,   494,   495,
     496,   497,   498,   499,   500,   501,   503,   505,   506,   507,
     508,   509,   510,   512,   513,   515,   516,   523,   524,   525,
     526,   527,   529,   530,   532,   533,   535,   536,   537,   538,
     541,   545,   546,   547,   548,   549,   550,   551,   552,   553,
     554,   555,   558,   559,   565,   566,   567,   568,   569,   570,
     571,   572,   573,   574,   575,   576,   577,   578,   579,   580,
     581,   582,   583,   584,   586,   587,   591,   592,   593,   594,
     595,   597,   598,   600,   601,   603,   604,   605,   606,   607,
     608,   609,   622,   625,   626,   630,   647,   648,   649,   651,
     652,   667,   668,   669,   672,   673,   679,   680,   681,   682,
     683,   684,   685,   686,   687,   688,   689,   690,   691,   692,
     693,   694,   695,   696,   697,   698,   701,   702,   711,   713,
     715,   717,   718,   721,   722,   723,   726,   728,   730,   732,
     734,   736,   738,   740,   744,   749,   753,   758,   762,   768,
     772,   778,   782,   789,   790,   793
};
#endif

#if YYDEBUG || YYERROR_VERBOSE || YYTOKEN_TABLE
/* YYTNAME[SYMBOL-NUM] -- String name of the symbol SYMBOL-NUM.
   First, the terminals, then, starting at YYNTOKENS, nonterminals. */
static const char *const yytname[] =
{
  "$end", "error", "$undefined", "CONSTRAINT", "RESET", "EVAL", "STEP",
  "LET", "GOTO", "MAXU", "MINU", "ABU", "EBU", "AU", "EU", "CONTEXT",
  "LAMBDA", "MODTYPE", "PROCESS", "MODULE", "ASYNC", "ECKLSPEC", "COMPUTE",
  "LTLSPEC", "SPEC", "FORMAT", "INVAR", "TRANS", "INIT", "DEFINE", "IVAR",
  "VAR", "JUSTICE", "COMPASSION", "FAIRNESS", "INVARSPEC", "IMPLEMENTS",
  "OUTPUT", "INPUT", "ASSIGN", "CONSTANT", "ISA", "BDD", "OVER", "CONS",
  "SCALAR", "OF", "ARRAY", "BOOLEAN", "RRCB", "LLCB", "RCB", "LCB", "RB",
  "LB", "RP", "LP", "SEMI", "ATLINE", "TWODOTS", "EQDEF", "TRUEEXP",
  "FALSEEXP", "SIGMA", "SELF", "APROPOS", "COLON", "ESAC", "CASE",
  "IFTHENELSE", "ELSE", "THEN", "IF", "ECKLWFF", "COMPWFF", "CTLWFF",
  "LTLWFF", "SIMPWFF", "INCONTEXT", "ATOM", "NUMBER", "QUOTE", "DL_ATOM",
  "COMMA", "IMPLIES", "IFF", "XNOR", "XOR", "OR", "AND", "NOT", "INTEND",
  "DESIRE", "BELIEVE", "CKNOW", "KNOW", "MMAX", "MMIN", "BUNTIL", "ABG",
  "ABF", "EBG", "EBF", "RELEASES", "TRIGGERED", "UNTIL", "SINCE", "AA",
  "EE", "AG", "EG", "AF", "EF", "AX", "EX", "OP_FUTURE", "OP_GLOBAL",
  "OP_NEXT", "OP_ONCE", "OP_HISTORICAL", "OP_NOTPRECNOT", "OP_PREC",
  "EPATH", "APATH", "GE", "LE", "GT", "LT", "NOTEQUAL", "EQUAL", "UNION",
  "SETIN", "MOD", "MINUS", "PLUS", "DIVIDE", "TIMES", "UMINUS",
  "SMALLINIT", "NEXT", "DOT", "$accept", "begin", "@1", "@2",
  "module_list", "module", "module_sign", "atom_list", "declarations",
  "declaration", "isa", "optsemi", "var", "input_var", "var_list",
  "ivar_list", "type", "itype", "constant_list", "constant", "subrange",
  "number", "module_type", "actual_params", "assign", "assign_list",
  "assign_type", "assign_expr", "context", "init", "init_expr", "invar",
  "invar_expr", "trans", "trans_expr", "define", "define_list",
  "define_expr", "fairness", "fair_expr", "justice", "justice_expr",
  "compassion", "compassion_expr", "spec", "ltlspec", "ecklspec",
  "invarspec", "compute", "compute_expr", "decl_var_id", "var_id",
  "simple_expr_list", "simple_expr", "simple_expr_set", "s_case_list",
  "next_expr", "next_expr_set", "n_case_list", "ctl_expr", "ctl_expr_set",
  "ctl_case_list", "ltl_expr", "ltl_orexpr", "ltl_andexpr",
  "ltl_binary_expr", "ltl_atomexpr", "ltl_case_expr", "ltl_simple_expr",
  "ltl_expr_set", "eckl_expr", "eckl_orexpr", "eckl_andexpr",
  "eckl_binary_expr", "agent_list", "var_id_list", "eckl_atomexpr",
  "eckl_case_expr", "eckl_simple_expr", "eckl_expr_set", "implements",
  "input", "output", "term_list", "command", "command_case", "trace",
  "state", 0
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
     295,   296,   297,   298,   299,   300,   301,   302,   303,   304,
     305,   306,   307,   308,   309,   310,   311,   312,   313,   314,
     315,   316,   317,   318,   319,   320,   321,   322,   323,   324,
     325,   326,   327,   328,   329,   330,   331,   332,   333,   334,
     335,   336,   337,   338,   339,   340,   341,   342,   343,   344,
     345,   346,   347,   348,   349,   350,   351,   352,   353,   354,
     355,   356,   357,   358,   359,   360,   361,   362,   363,   364,
     365,   366,   367,   368,   369,   370,   371,   372,   373,   374,
     375,   376,   377,   378,   379,   380,   381,   382,   383,   384,
     385,   386,   387,   388,   389,   390,   391,   392,   393,   394,
     395
};
# endif

/* YYR1[YYN] -- Symbol number of symbol that rule YYN derives.  */
static const unsigned char yyr1[] =
{
       0,   141,   143,   142,   144,   142,   145,   145,   146,   147,
     147,   147,   148,   148,   149,   149,   150,   150,   150,   150,
     150,   150,   150,   150,   150,   150,   150,   150,   150,   150,
     150,   150,   150,   150,   150,   151,   152,   152,   153,   154,
     155,   155,   156,   156,   157,   157,   157,   157,   157,   157,
     158,   158,   158,   158,   159,   159,   160,   160,   160,   160,
     161,   162,   162,   162,   163,   163,   163,   164,   165,   166,
     166,   167,   167,   167,   168,   169,   169,   169,   170,   171,
     172,   173,   174,   175,   176,   177,   177,   178,   179,   180,
     181,   182,   183,   184,   185,   186,   187,   188,   189,   190,
     190,   191,   191,   191,   191,   192,   192,   192,   192,   192,
     193,   193,   194,   194,   194,   194,   194,   194,   194,   194,
     194,   194,   194,   194,   194,   194,   194,   194,   194,   194,
     194,   194,   194,   194,   194,   194,   194,   194,   194,   194,
     194,   195,   195,   196,   196,   197,   197,   197,   197,   197,
     197,   197,   197,   197,   197,   197,   197,   197,   197,   197,
     197,   197,   197,   197,   197,   197,   197,   197,   197,   197,
     197,   197,   197,   197,   197,   198,   198,   199,   199,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   201,   201,   202,   202,   203,   203,   203,
     203,   203,   204,   204,   205,   205,   206,   206,   206,   206,
     206,   207,   207,   207,   207,   207,   207,   207,   207,   207,
     207,   207,   208,   208,   209,   209,   209,   209,   209,   209,
     209,   209,   209,   209,   209,   209,   209,   209,   209,   209,
     209,   209,   209,   209,   210,   210,   211,   211,   211,   211,
     211,   212,   212,   213,   213,   214,   214,   214,   214,   214,
     214,   214,   215,   216,   216,   217,   217,   217,   217,   217,
     217,   217,   217,   217,   218,   218,   219,   219,   219,   219,
     219,   219,   219,   219,   219,   219,   219,   219,   219,   219,
     219,   219,   219,   219,   219,   219,   220,   220,   221,   222,
     223,   224,   224,   225,   225,   225,   226,   226,   226,   226,
     226,   226,   226,   226,   226,   226,   226,   226,   226,   226,
     226,   226,   226,   227,   227,   228
};

/* YYR2[YYN] -- Number of symbols composing right hand side of rule YYN.  */
static const unsigned char yyr2[] =
{
       0,     2,     0,     2,     0,     2,     1,     2,     3,     1,
       3,     4,     1,     3,     0,     2,     1,     1,     1,     1,
       1,     1,     1,     1,     1,     1,     1,     1,     1,     1,
       1,     1,     1,     1,     1,     2,     0,     1,     2,     2,
       0,     5,     0,     5,     1,     1,     3,     4,     1,     2,
       1,     1,     3,     4,     1,     3,     1,     1,     1,     1,
       3,     1,     2,     2,     1,     3,     4,     1,     2,     0,
       2,     4,     7,     7,     1,     1,     3,     4,     3,     1,
       3,     1,     3,     1,     2,     0,     5,     1,     3,     1,
       3,     1,     3,     5,     3,     3,     3,     3,     3,     6,
       6,     1,     3,     3,     4,     1,     1,     3,     3,     4,
       1,     3,     1,     1,     1,     1,     1,     3,     3,     3,
       3,     3,     3,     3,     2,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     3,     3,     3,     3,     3,     3,
       7,     1,     3,     0,     5,     1,     1,     1,     1,     1,
       4,     3,     3,     3,     3,     3,     3,     3,     2,     3,
       3,     3,     3,     3,     3,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     7,     1,     3,     0,     5,     1,
       1,     1,     1,     1,     3,     3,     3,     3,     3,     3,
       3,     2,     3,     3,     3,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     3,     3,     3,     2,     2,     2,
       2,     2,     2,     6,     6,     7,     7,     3,     3,     3,
       3,     3,     3,     1,     3,     0,     5,     1,     3,     3,
       3,     3,     1,     3,     1,     3,     1,     3,     3,     3,
       3,     2,     2,     2,     2,     2,     2,     2,     2,     3,
       3,     1,     0,     5,     1,     1,     1,     1,     1,     3,
       3,     3,     3,     3,     3,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     1,     3,     1,     3,     3,     3,
       3,     1,     3,     1,     3,     1,     3,     3,     3,     3,
       3,     3,     3,     1,     3,     2,     2,     2,     2,     2,
       2,     3,     3,     1,     0,     5,     1,     1,     1,     1,
       1,     3,     3,     3,     3,     3,     3,     3,     3,     3,
       3,     3,     3,     3,     3,     3,     1,     3,     2,     2,
       3,     1,     3,     1,     2,     1,     3,     5,     3,     3,
       3,     3,     3,     3,     5,     3,     5,     3,     5,     3,
       5,     3,     5,     1,     3,     3
};

/* YYDEFACT[STATE-NAME] -- Default rule to reduce with in state
   STATE-NUM when YYTABLE doesn't specify something else to do.  Zero
   means the default is an error.  */
static const unsigned short int yydefact[] =
{
       4,     0,     0,     0,     1,     0,     3,     6,   335,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     5,   333,     9,    14,     7,   334,     0,     0,   116,
     115,     0,   106,   143,   105,    61,     0,     0,     0,   114,
     113,   112,     0,     0,     0,   183,   182,   225,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,   181,   180,   179,     0,     0,     0,   353,     0,     0,
       0,     0,   149,   148,     0,   177,     0,     0,   147,   146,
       0,   145,    83,     0,    79,     0,    89,     0,     0,   310,
     309,   304,     0,     0,     0,     0,     0,     0,   308,   307,
     306,     0,   276,   281,   283,     0,   285,   303,     0,     0,
       0,     0,     0,     0,   258,   257,   252,     0,     0,     0,
       0,     0,     0,     0,     0,   256,   255,   254,     0,   227,
     232,   234,   236,   251,     0,     0,     8,   141,     0,     0,
       0,     0,     0,   124,    63,    62,     0,     0,     0,   342,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,   223,
       0,   179,     0,     0,     0,     0,   191,     0,     0,     0,
       0,     0,     0,     0,   212,   211,   210,   209,   208,   207,
       0,   338,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,   336,     0,   175,     0,     0,     0,
       0,     0,   158,     0,   341,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,   339,   340,   326,     0,   306,     0,
     303,     0,     0,     0,   306,   295,   300,   299,   298,   297,
     296,     0,     0,     0,     0,   349,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
     351,     0,   345,     0,   274,     0,     0,   251,     0,     0,
     241,   247,   245,   242,   248,   246,   244,   243,   347,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,   343,     0,    10,    12,     0,     0,     0,
       0,     0,     0,     0,     0,    85,    42,    40,     0,     0,
       0,     0,     0,     0,    40,    69,     0,    15,    16,    17,
      18,    19,    20,    21,    22,    23,    24,    25,    26,    28,
      29,    30,    27,    31,    32,    33,    34,   136,     0,   117,
       0,     0,   139,    60,     0,   107,   108,   118,   119,   122,
     121,   120,   123,   135,   134,   133,   132,   131,   130,   137,
     138,   129,   126,   125,   128,   127,   203,     0,     0,   184,
     292,     0,   206,   220,   218,   219,   217,     0,     0,   221,
     185,   186,   189,   188,   187,   190,   202,   201,   200,   199,
     198,   197,   204,   205,   196,   193,   192,   195,   194,   222,
       0,   355,   354,   170,     0,   151,     0,     0,   173,     0,
     152,   153,   156,   155,   154,   157,   169,   168,   167,   166,
     165,   164,   171,   172,   163,   160,   159,   162,   161,   323,
       0,   301,   311,     0,   302,   291,   290,   289,   287,    75,
       0,   277,   278,   280,   279,   282,   284,   286,   288,     0,
     322,   321,   320,   319,   318,   317,   324,   325,   316,   313,
     312,   315,   314,     0,     0,     0,     0,   271,     0,   249,
     259,     0,   250,     0,   228,   229,   231,   230,   233,   235,
     239,   240,   237,   238,     0,   270,   269,   268,   267,   266,
     265,   272,   273,   264,   261,   260,   263,   262,     0,    11,
       0,    36,    36,    36,    36,    36,    81,    36,    36,    84,
      39,    38,    36,    91,     0,    36,    36,    36,   328,   331,
       0,   329,    68,    35,   142,     0,     0,   109,   224,   293,
     294,     0,     0,     0,     0,     0,   337,   176,     0,     0,
     150,   327,     0,     0,   350,     0,     0,     0,     0,   352,
     346,   275,     0,   348,     0,   344,    13,    37,    96,    98,
      95,    94,    80,    82,    78,   101,     0,     0,     0,    90,
       0,    92,    88,    97,   330,     0,     0,     0,    70,     0,
       0,   143,   225,     0,     0,     0,     0,     0,   177,   304,
       0,    76,     0,     0,   252,     0,     0,     0,     0,     0,
       0,   332,     0,     0,     0,     0,   144,   226,     0,   213,
       0,   214,     0,   178,   305,    77,   100,    99,   253,     0,
       0,    87,   102,   103,     0,    50,     0,     0,    51,     0,
       0,    44,     0,    64,     0,    45,    48,     0,     0,     0,
       0,   140,   215,   216,   174,   104,    86,     0,    59,    58,
      56,     0,    54,    57,    43,    49,     0,     0,     0,    41,
      93,     0,     0,    71,     0,    52,     0,     0,    46,    65,
       0,    67,   110,     0,     0,    53,    55,    47,    66,     0,
       0,     0,    74,   111,    72,    73
};

/* YYDEFGOTO[NTERM-NUM]. */
static const short int yydefgoto[] =
{
      -1,     1,     2,     3,     6,     7,    24,   337,   136,   357,
     358,   598,   359,   360,   551,   550,   674,   667,   691,   692,
      61,    62,   676,   710,   361,   562,   618,   721,   480,   362,
      83,   363,   545,   364,    80,   365,   549,   660,   366,    85,
     367,   552,   368,   555,   369,   370,   371,   372,   373,   110,
     608,    63,   711,    84,   138,   142,    82,   217,   221,   174,
     170,   175,   298,   129,   130,   131,   132,   299,   133,   295,
     249,   102,   103,   104,    65,   173,   106,   252,   107,   247,
     374,   375,   376,   560,    21,    22,    68,    69
};

/* YYPACT[STATE-NUM] -- Index in YYTABLE of the portion describing
   STATE-NUM.  */
#define YYPACT_NINF -255
static const short int yypact[] =
{
       2,    35,    28,  1452,  -255,    14,    28,  -255,    45,  1317,
    1586,   172,    36,   326,  1317,  1317,  1811,   -88,  1586,  1701,
    1317,  -255,  -255,    83,  -255,  -255,  -255,  1317,  1317,  -255,
    -255,    81,  -255,  1317,  -255,  -255,  1317,    88,    93,  -255,
     176,    -4,  2296,  1586,  1586,  -255,  -255,  1586,  1586,   162,
     162,   162,   162,   183,   194,  1586,  1586,  1586,  1586,  1586,
    1586,  -255,   176,   -40,  2349,   203,    21,  -255,   197,   -23,
     326,   326,  -255,  -255,   286,   326,   326,   289,  -255,   176,
     339,    -4,  2765,   346,  2818,   347,  2818,  1811,  1811,  -255,
    -255,  1811,  1886,  1886,  1886,  1886,  1886,  1886,  -255,   176,
     -22,   336,   600,   294,   302,   314,  -255,   606,   356,   357,
     340,  2191,  1701,  1701,  -255,  -255,  1701,  1701,  1701,  1701,
    1701,  1701,  1701,  1701,  1701,  -255,   176,    -4,   341,   760,
     331,    96,  -255,  1034,  2283,   -33,  2012,  2818,    89,  1977,
     344,  2262,   348,  1337,  -255,  -255,   162,  1317,   133,  -255,
    1317,  1317,  1317,  1317,  1317,  1317,  1317,  1317,  1317,  1317,
    1317,  1317,  1317,  1317,  1317,  1317,  1317,  1317,  1317,  2831,
     127,   -15,  2043,   369,  2574,   358,  1501,  1586,   176,  1586,
    1586,  1586,  1586,  1586,  1501,  1501,  1501,  1501,  1501,  1501,
    1586,  -255,  1586,  1586,  1586,  1586,  1586,  1586,  1586,  1586,
    1586,  1586,  1586,  1586,  1586,  1586,  1586,  1586,  1586,  1586,
    1586,  1586,  1317,   352,  -255,   353,  2765,   160,  2059,   355,
    2598,   370,  1577,  1317,  -255,   326,   326,   326,   326,   326,
     326,   326,   326,   326,   326,   326,   326,   326,   326,   326,
     326,   326,   326,   326,  -255,  -255,  -255,   164,   -39,   381,
     690,   375,   379,  1811,    -4,  -255,  -255,  -255,  -255,  -255,
    -255,  1886,  1886,  1886,  1886,  -255,   371,  1811,  1811,  1811,
    1811,  1811,  1811,  1886,  1886,   969,   969,   969,   969,   969,
     969,   969,   969,   969,   969,   969,   969,   969,  1586,  1586,
    -255,   371,  -255,   371,  -255,   287,   394,   703,   392,   395,
    -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,   371,
    1701,  1701,  1701,  1701,  1701,  1701,  1701,  1701,  1701,  1701,
    1015,  1015,  1015,  1015,  1015,  1015,  1015,  1015,  1015,  1015,
    1015,  1015,  1015,  -255,   371,  -255,  -255,   -54,  1811,   -88,
    1701,  1586,  1317,   326,  1317,  -255,  -255,  -255,  1317,   407,
    1317,  1317,   400,   172,  -255,  -255,   402,  -255,  -255,  -255,
    -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,
    -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,  1317,  -255,
     362,  1317,  -255,  -255,   342,  -255,  -255,  2818,  1603,   981,
     981,   981,  1337,   377,   377,   377,   377,   377,   377,   426,
     558,   437,   105,   105,  -255,  -255,  -255,  1586,   172,  -255,
    -255,  1586,  -255,  1501,  1501,  1501,  1501,  2735,  2750,  1501,
    2831,  2110,  1192,  1192,  1192,  1501,   386,   386,   386,   386,
     386,   386,   453,   717,   462,   110,   110,  -255,  -255,  1501,
    2382,  -255,  -255,  -255,   326,  -255,   367,   326,  -255,  2125,
    2765,  2844,  1441,  1441,  1441,  1577,   408,   408,   408,   408,
     408,   408,   580,   743,   475,   157,   157,  -255,  -255,  -255,
    1811,  -255,  -255,  1811,  -255,  -255,  -255,  -255,  -255,  -255,
     -34,  -255,   396,   396,   396,   294,   302,  -255,  -255,   969,
     445,   445,   445,   445,   445,   445,   635,   787,   480,   163,
     163,  -255,  -255,  2628,  2652,   -21,    -6,  -255,  1701,  -255,
    -255,  1701,  -255,    20,  -255,   409,   409,   409,   331,    96,
    -255,  -255,  -255,  -255,  1015,   543,   543,   543,   543,   543,
     543,   641,   852,   488,   208,   208,  -255,  -255,   117,  -255,
     403,   441,   441,   441,  2402,   441,  2818,   441,   441,   421,
     421,   421,   441,  2818,  1317,   441,   441,   441,  -255,    -4,
     -55,   421,   100,  -255,  2818,   162,  2435,  -255,  2831,    22,
    -255,  2468,   162,  1586,   162,  1586,  -255,  2765,   162,  2488,
    -255,  -255,   444,  1317,  -255,   425,   690,  1586,  1586,  -255,
    -255,  -255,   448,  -255,   703,  -255,  -255,  -255,  -255,  -255,
    -255,  -255,  -255,  -255,  -255,  -255,   109,   311,   313,  -255,
    2682,  -255,  -255,  -255,  -255,   172,   458,   467,  -255,   196,
     471,  1317,  1586,  1586,   401,  1586,   676,   493,   326,  1811,
     802,  -255,   911,   930,  1701,  1317,   326,   312,   -35,    42,
    1317,    -4,   172,   172,  1317,  1317,  -255,  -255,   997,  -255,
    1091,  -255,   326,  -255,  -255,  -255,  -255,  -255,  -255,  1104,
     490,  2765,  -255,  -255,   162,  -255,   360,   491,  -255,   472,
     162,  -255,   360,   494,   496,  -255,  -255,  2178,   -17,    37,
    2501,  2818,  -255,  -255,  2765,  -255,  -255,   508,  -255,  -255,
    -255,   329,  -255,  -255,  -255,  -255,   509,   330,   538,  -255,
    -255,   504,   507,  -255,   -35,  -255,   360,    42,  -255,  -255,
     513,   499,  2818,  1317,   326,  -255,  -255,  -255,  -255,  1317,
    2521,   535,  2765,  2818,  -255,  -255
};

/* YYPGOTO[NTERM-NUM].  */
static const short int yypgoto[] =
{
    -255,  -255,  -255,  -255,  -255,   597,  -255,  -255,  -255,  -255,
    -255,  -100,  -255,  -255,   250,  -255,  -102,   -72,   -38,   -73,
     631,    -9,   -32,  -255,  -255,  -255,  -255,  -255,    75,  -255,
     295,  -255,   290,  -255,   299,  -255,  -255,  -255,  -255,   288,
    -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255,   309,
    -149,  1271,  -255,  1647,  -255,    31,   -45,  -255,    25,  1877,
    -255,    27,   -16,  -254,   351,   345,     9,    32,   -41,  -255,
      33,  -205,   383,   384,    79,   260,   112,    41,    77,  -255,
    -255,  -255,  -255,  -255,  -255,  -255,  -255,  -255
};

/* YYTABLE[YYPACT[STATE-NUM]].  What to do in state STATE-NUM.  If
   positive, shift that token.  If negative, reduce the rule which
   number is the opposite.  If zero, do what YYDEFACT says.
   If YYTABLE_NINF, syntax error.  */
#define YYTABLE_NINF -294
static const short int yytable[] =
{
      40,   539,   614,   128,    79,    40,    40,    99,   108,   109,
     126,    40,   664,   665,   147,   147,  -293,   666,    40,    40,
     583,    -2,   335,   584,    40,   216,   218,    40,   615,   540,
     220,   222,   147,   583,   214,     4,   589,   147,   701,   147,
     178,   178,   178,   178,   408,    35,   336,     5,   583,   101,
     147,   590,   261,   262,   263,   190,   264,   515,   516,   517,
     669,    79,    79,   482,   483,   484,    79,    79,   408,   261,
     262,   263,   297,   264,   583,   147,   147,   593,    99,    99,
     190,   212,    99,    99,    99,    99,    99,    99,    99,   670,
     671,   147,   702,    23,   672,   105,   294,   296,    37,    38,
     148,   148,    26,   126,   126,   408,   585,   126,   126,   126,
     126,   126,   126,   126,   126,   126,    67,   215,   148,   585,
     246,   673,    35,   148,   251,   148,   300,   301,   302,   303,
     304,   305,   306,   307,   585,   140,   148,   383,    40,   135,
     377,    40,    40,    40,    40,    40,    40,    40,    40,    40,
      40,    40,    40,    40,    40,    40,    40,    40,    40,    40,
     585,   148,   148,   635,    32,   250,   105,   105,   144,   636,
     105,   583,   378,   145,   595,    37,    38,   148,   406,    34,
     450,   451,   452,   453,   454,   455,   456,   457,   458,   459,
     460,   461,   462,   463,   464,   465,   466,   467,   468,   316,
     317,   318,   319,    40,   255,   256,   257,   258,   259,   260,
     407,   443,   385,   386,    40,   469,    79,    79,    79,    79,
      79,    79,    79,    79,    79,    79,    79,    79,    79,    79,
      79,    79,    79,    79,    79,   146,    32,   182,   616,   617,
     167,   168,    35,   444,    99,   209,   210,   470,   183,   637,
     147,    34,    99,    99,    99,    99,   644,   585,    99,    99,
      99,    99,    99,    99,    99,    99,    99,    99,    99,    99,
      99,    99,    99,    99,    99,    99,    99,    99,    99,   525,
     526,   527,   528,   529,   530,   531,   532,   533,   534,   535,
     536,   537,   242,   243,   514,    37,    38,   211,   286,   287,
     481,   126,   126,   126,   126,   126,   126,   126,   126,   126,
     126,   126,   126,   126,   126,   126,   126,   126,   126,   126,
     126,   126,   126,   126,   543,   520,   521,   522,   523,    99,
     250,   126,   105,    40,    79,    40,   148,   213,   507,    40,
     219,    40,    40,   331,   332,   223,   105,   105,   105,   105,
     105,   105,   490,   491,   492,   493,   494,   495,   496,   497,
     498,   499,   500,   501,   502,   635,   505,   635,   506,    40,
     508,   541,    40,   475,   476,   477,   478,   638,    70,   639,
     705,   708,    71,   272,   513,   487,   488,    72,    73,    74,
      32,   662,   663,   265,    75,   567,   224,   290,   308,   577,
     606,   607,   579,   244,   245,    34,    35,   273,   274,   538,
     288,   289,   706,   706,   266,   382,    76,   105,   291,   309,
     315,   688,   689,   380,   410,   412,   150,   151,   152,   153,
     154,   155,   441,   442,   446,    79,   471,   448,    79,   690,
      35,   473,   599,   600,   601,   602,   474,   603,   604,   509,
     479,   637,   609,   637,   649,   611,   612,   613,   511,    37,
      38,    99,   512,   554,    99,    77,   156,   157,   158,   159,
     160,   161,   162,   163,   164,   165,   166,   167,   168,   558,
      99,   563,   596,   594,   271,   192,   193,   194,   195,   196,
     197,   565,   591,    37,    38,   592,   578,   314,   597,   126,
     605,   629,   126,   581,   631,   634,   582,   162,   163,   164,
     165,   166,   167,   168,   642,   126,   204,   205,   206,   207,
     208,   209,   210,   643,   645,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,   237,   238,
     239,   240,   241,   242,   243,    40,   652,   686,   694,   105,
     698,   673,   105,   699,   704,   707,   178,   163,   164,   165,
     166,   167,   168,   178,   713,   178,   586,   714,   718,   178,
     165,   166,   167,   168,    40,   281,   282,   283,   284,   285,
     286,   287,   719,   220,   205,   206,   207,   208,   209,   210,
      27,   661,   725,   709,    28,   207,   208,   209,   210,    29,
      30,    31,    32,    25,   561,   717,    33,   684,   240,   241,
     242,   243,    40,   284,   285,   286,   287,    34,    35,    79,
      99,   329,   330,   331,   332,   126,    40,    79,    36,   178,
     178,    40,   715,   716,   697,    40,    40,   695,   556,   548,
      39,   557,   547,    79,    78,    39,    39,    98,   542,   647,
     125,    39,   646,   653,   485,   178,   486,   693,    39,    39,
     519,   178,   251,   693,    39,   518,   658,    39,   570,   722,
     654,    37,    38,   326,   327,   328,   329,   330,   331,   332,
     177,   179,   180,   181,   267,   268,   269,   270,   271,    40,
     164,   165,   166,   167,   168,   178,     0,   693,   178,     0,
       0,    78,    78,     0,    40,    79,    78,    78,   105,     0,
      40,   238,   239,   240,   241,   242,   243,     0,    98,    98,
       0,     0,    98,    98,    98,    98,    98,    98,    98,   651,
     275,   276,   277,   278,   279,   280,   281,   282,   283,   284,
     285,   286,   287,   125,   125,   472,     0,   125,   125,   125,
     125,   125,   125,   125,   125,   125,     0,     0,   510,     0,
     192,   193,   194,   195,   196,   197,   282,   283,   284,   285,
     286,   287,   327,   328,   329,   330,   331,   332,    39,     0,
       0,    39,    39,    39,    39,    39,    39,    39,    39,    39,
      39,    39,    39,    39,    39,    39,    39,    39,    39,    39,
     198,   199,   200,   201,   202,   203,   204,   205,   206,   207,
     208,   209,   210,     0,   275,   276,   277,   278,   279,   280,
     281,   282,   283,   284,   285,   286,   287,   320,   321,   322,
     323,   324,   325,   326,   327,   328,   329,   330,   331,   332,
       0,     0,     0,    39,   310,   311,   312,   313,   314,   206,
     207,   208,   209,   210,    39,   655,    78,    78,    78,    78,
      78,    78,    78,    78,    78,    78,    78,    78,    78,    78,
      78,    78,    78,    78,    78,   239,   240,   241,   242,   243,
       0,     0,     0,     0,    98,     0,   150,   151,   152,   153,
     154,   155,    98,    98,    98,    98,     0,     0,    98,    98,
      98,    98,    98,    98,    98,    98,    98,    98,    98,    98,
      98,    98,    98,    98,    98,    98,    98,    98,    98,   283,
     284,   285,   286,   287,     0,     0,   156,   157,   158,   159,
     160,   161,   162,   163,   164,   165,   166,   167,   168,     0,
       0,   125,   125,   125,   125,   125,   125,   125,   125,   125,
     125,   125,   125,   125,   125,   125,   125,   125,   125,   125,
     125,   125,   125,   125,   656,     0,     0,     0,     0,    98,
       0,   125,     0,    39,    78,    39,     0,     0,     0,    39,
       0,    39,    39,   657,   328,   329,   330,   331,   332,     0,
       0,     0,     0,     0,     0,   192,   193,   194,   195,   196,
     197,     0,     0,     0,     0,     0,     0,     0,     0,    39,
       0,     0,    39,     0,   192,   193,   194,   195,   196,   197,
       0,    87,     0,     0,     0,   489,     0,     0,     0,     0,
      89,    90,     0,    32,     0,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,    34,    35,
     682,     0,     0,     0,   198,   199,   200,   201,   202,   203,
     204,   205,   206,   207,   208,   209,   210,   112,     0,     0,
     155,   524,     0,     0,     0,    78,   114,   115,    78,    32,
       0,   192,   193,   194,   195,   196,   197,     0,     0,     0,
       0,     0,     0,     0,    34,    35,     0,     0,     0,     0,
       0,    98,    37,    38,    98,   156,   157,   158,   159,   160,
     161,   162,   163,   164,   165,   166,   167,   168,     0,     0,
      98,   198,   199,   200,   201,   202,   203,   204,   205,   206,
     207,   208,   209,   210,     0,     0,     0,     0,     0,   125,
       0,     0,   125,     0,   683,     0,     0,     0,    37,    38,
       0,     0,     0,     0,     0,   125,     0,   685,   320,   321,
     322,   323,   324,   325,   326,   327,   328,   329,   330,   331,
     332,     0,     0,     0,     0,   192,   193,   194,   195,   196,
     197,     0,     0,     0,     0,    39,     0,     0,   150,   151,
     152,   153,   154,   155,     0,     0,   620,     0,     0,     0,
       0,     0,     0,   623,     0,   625,     0,     0,     0,   627,
       0,     0,     0,     0,    39,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,   156,   157,
     158,   159,   160,   161,   162,   163,   164,   165,   166,   167,
     168,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,    39,     0,     0,     0,     0,     0,     0,    78,
      98,     0,     0,     0,     0,   125,    39,    78,     0,   668,
     675,    39,     0,     0,     0,    39,    39,     0,     0,     0,
      41,   197,    66,    78,    81,    41,    41,   100,     0,     0,
     127,    41,     0,     0,     0,   687,     0,     0,    41,    41,
       0,   696,     0,     0,    41,     0,     0,    41,     0,     0,
       0,     0,     0,     0,     0,   171,   198,   199,   200,   201,
     202,   203,   204,   205,   206,   207,   208,   209,   210,    39,
       0,     0,     0,     0,     0,   668,     0,     0,   675,     0,
       0,    81,    81,     0,    39,    78,    81,    81,     0,     0,
      39,     0,     0,     0,     0,     0,     0,     0,   100,   248,
       0,     0,   100,   254,   254,   254,   254,   254,   254,    27,
       0,     0,     0,    28,     0,     0,     0,     0,    29,    30,
      31,    32,     0,   127,   127,    33,     0,   127,   127,   127,
     127,   127,   127,   127,   127,   127,    34,    35,     0,     0,
       0,     0,     0,     0,     0,     0,     0,    36,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,    41,     0,
       0,    41,    41,    41,    41,    41,    41,    41,    41,    41,
      41,    41,    41,    41,    41,    41,    41,    41,    41,    41,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
      37,    38,     0,     8,     0,     9,     0,    10,     0,    11,
      12,   156,   157,   158,   159,   160,   161,   162,   163,   164,
     165,   166,   167,   168,     0,     0,     0,     0,     0,    13,
      14,     0,     0,    41,     0,     0,    15,     0,     0,     0,
       0,     0,     0,     0,    41,     0,    81,    81,    81,    81,
      81,    81,    81,    81,    81,    81,    81,    81,    81,    81,
      81,    81,    81,    81,    81,     0,     0,     0,     0,     0,
       0,     0,     0,     0,   100,    16,    17,    18,    19,    20,
     230,     0,   254,   254,   254,   254,     0,     0,   100,   100,
     100,   100,   100,   100,   254,   254,   254,   254,   254,   254,
     254,   254,   254,   254,   254,   254,   254,   254,   254,     0,
       0,     0,     0,     0,     0,   231,   232,   233,   234,   235,
     236,   237,   238,   239,   240,   241,   242,   243,     0,     0,
       0,   127,   127,   127,   127,   127,   127,   127,   127,   127,
     127,   127,   127,   127,   127,   127,   127,   127,   127,   127,
     127,   127,   127,   127,     0,     0,     0,     0,     0,   100,
       0,   127,     0,    41,    81,    41,     0,     0,     0,    41,
       0,    41,    41,     0,   559,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,    43,     0,
       0,     0,    44,     0,     0,     0,     0,    45,    46,    41,
      32,     0,    41,     0,    47,     0,    42,     0,     0,     0,
       0,     0,    86,     0,     0,    34,    35,   134,     0,     0,
       0,     0,     0,     0,   137,   139,    48,     0,     0,   569,
     141,     0,     0,   143,     0,    49,    50,    51,    52,   152,
     153,   154,   155,    53,    54,    55,    56,    57,    58,    59,
      60,   231,   232,   233,   234,   235,   236,   237,   238,   239,
     240,   241,   242,   243,     0,    81,     0,     0,    81,    37,
      38,     0,     0,     0,     0,     0,     0,   156,   157,   158,
     159,   160,   161,   162,   163,   164,   165,   166,   167,   168,
       0,   100,     0,     0,   100,     0,     0,     0,     0,     0,
       0,     0,     0,   112,     0,     0,     0,   113,     0,     0,
     254,     0,   114,   115,     0,    32,     0,     0,     0,   116,
       0,     0,     0,     0,     0,     0,     0,     0,     0,   127,
      34,    35,   127,     0,     0,     0,     0,     0,     0,     0,
       0,   117,     0,     0,   384,   127,     0,   387,   388,   389,
     390,   391,   392,   393,   394,   395,   396,   397,   398,   399,
     400,   401,   402,   403,   404,   405,   118,   119,   120,   121,
     122,   123,   124,     0,     0,    41,     0,     0,     0,     0,
       0,     0,     0,   619,    37,    38,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,    41,     0,     0,     0,     0,   440,
       0,     0,     0,    87,     0,     0,     0,    88,     0,     0,
     449,     0,    89,    90,     0,    32,     0,     0,     0,    91,
       0,     0,     0,     0,     0,     0,   641,    64,     0,     0,
      34,    35,    41,     0,     0,   111,     0,     0,     0,    81,
     100,    92,     0,     0,     0,   127,    41,    81,     0,     0,
       0,    41,     0,   678,   679,    41,    41,     0,    93,    94,
     169,   172,     0,    81,     0,   176,    95,    96,    97,     0,
       0,     0,   184,   185,   186,   187,   188,   189,    87,     0,
       0,     0,   253,     0,    37,    38,     0,    89,    90,     0,
      32,     0,     0,     0,    91,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,    34,    35,     0,     0,    41,
       0,     0,     0,     0,     0,     0,    92,     0,     0,     0,
       0,     0,     0,     0,    41,    81,     0,     0,     0,   546,
      41,     0,     0,    93,    94,   553,     0,    86,   546,     0,
       0,    95,    96,    97,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,    37,
      38,     0,     0,     0,     0,   564,     0,     0,   566,     0,
       0,     0,   379,   338,   339,   340,   341,     0,   342,   343,
     344,   345,   346,   347,   348,   349,   350,   351,   352,   353,
     354,   355,     0,   356,   413,     0,   414,   415,   416,   417,
     418,   150,   151,   152,   153,   154,   155,   419,     0,   420,
     421,   422,   423,   424,   425,   426,   427,   428,   429,   430,
     431,   432,   433,   434,   435,   436,   437,   438,   439,     0,
       0,     0,     0,     0,     0,     0,     0,     0,   409,     0,
       0,   156,   157,   158,   159,   160,   161,   162,   163,   164,
     165,   166,   167,   168,   445,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,   192,   193,   194,
     195,   196,   197,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,   225,   226,   227,   228,   229,   230,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,   503,   504,   198,   199,   200,
     201,   202,   203,   204,   205,   206,   207,   208,   209,   210,
     580,     0,     0,   231,   232,   233,   234,   235,   236,   237,
     238,   239,   240,   241,   242,   243,   194,   195,   196,   197,
       0,   610,     0,     0,     0,     0,     0,     0,     0,   150,
     151,   152,   153,   154,   155,     0,     0,     0,   544,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
     630,     0,     0,   700,   198,   199,   200,   201,   202,   203,
     204,   205,   206,   207,   208,   209,   210,     0,   292,   156,
     157,   158,   159,   160,   161,   162,   163,   164,   165,   166,
     167,   168,   150,   151,   152,   153,   154,   155,   141,   293,
       0,     0,     0,     0,     0,   192,   193,   194,   195,   196,
     197,     0,   659,     0,   568,     0,     0,   677,   571,     0,
       0,   680,   681,     0,     0,     0,     0,     0,     0,     0,
       0,     0,   156,   157,   158,   159,   160,   161,   162,   163,
     164,   165,   166,   167,   168,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,   381,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
     333,     0,     0,     0,     0,   712,   150,   151,   152,   153,
     154,   155,     0,   149,     0,     0,     0,     0,     0,     0,
     720,   334,     0,     0,     0,     0,   723,   150,   151,   152,
     153,   154,   155,     0,     0,     0,     0,     0,     0,     0,
     150,   151,   152,   153,   154,   155,   156,   157,   158,   159,
     160,   161,   162,   163,   164,   165,   166,   167,   168,     0,
       0,     0,     0,     0,     0,     0,   191,   156,   157,   158,
     159,   160,   161,   162,   163,   164,   165,   166,   167,   168,
     156,   157,   158,   159,   160,   161,   162,   163,   164,   165,
     166,   167,   168,   192,   193,   194,   195,   196,   197,   576,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
     624,     0,   626,     0,     0,     0,     0,     0,     0,   597,
       0,     0,     0,     0,   632,   633,   150,   151,   152,   153,
     154,   155,     0,   198,   199,   200,   201,   202,   203,   204,
     205,   206,   207,   208,   209,   210,   192,   193,   194,   195,
     196,   197,   621,     0,     0,     0,     0,     0,     0,     0,
     648,     0,   650,     0,     0,     0,   156,   157,   158,   159,
     160,   161,   162,   163,   164,   165,   166,   167,   168,   150,
     151,   152,   153,   154,   155,   622,   198,   199,   200,   201,
     202,   203,   204,   205,   206,   207,   208,   209,   210,     0,
       0,     0,     0,     0,     0,   628,     0,     0,     0,     0,
       0,     0,   192,   193,   194,   195,   196,   197,   703,   156,
     157,   158,   159,   160,   161,   162,   163,   164,   165,   166,
     167,   168,   225,   226,   227,   228,   229,   230,   724,     0,
       0,     0,     0,     0,     0,   150,   151,   152,   153,   154,
     155,     0,   198,   199,   200,   201,   202,   203,   204,   205,
     206,   207,   208,   209,   210,   150,   151,   152,   153,   154,
     155,     0,   231,   232,   233,   234,   235,   236,   237,   238,
     239,   240,   241,   242,   243,   156,   157,   158,   159,   160,
     161,   162,   163,   164,   165,   166,   167,   168,     0,     0,
     411,     0,     0,     0,     0,   156,   157,   158,   159,   160,
     161,   162,   163,   164,   165,   166,   167,   168,   192,   193,
     194,   195,   196,   197,   447,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,   225,   226,   227,   228,   229,   230,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,   198,   199,
     200,   201,   202,   203,   204,   205,   206,   207,   208,   209,
     210,   587,   192,   193,   194,   195,   196,   197,     0,     0,
       0,     0,   231,   232,   233,   234,   235,   236,   237,   238,
     239,   240,   241,   242,   243,   588,   192,   193,   194,   195,
     196,   197,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,   198,   199,   200,   201,   202,   203,   204,   205,
     206,   207,   208,   209,   210,   640,   150,   151,   152,   153,
     154,   155,     0,     0,     0,     0,   198,   199,   200,   201,
     202,   203,   204,   205,   206,   207,   208,   209,   210,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,   156,   157,   158,   159,
     160,   161,   162,   163,   164,   165,   166,   167,   168,   192,
     193,   194,   195,   196,   197,     0,     0,     0,     0,     0,
       0,     0,     0,   572,   192,   193,   194,   195,   196,   197,
     573,     0,     0,     0,     0,     0,     0,     0,   574,   225,
     226,   227,   228,   229,   230,   575,     0,     0,     0,   198,
     199,   200,   201,   202,   203,   204,   205,   206,   207,   208,
     209,   210,     0,     0,   198,   199,   200,   201,   202,   203,
     204,   205,   206,   207,   208,   209,   210,     0,     0,   231,
     232,   233,   234,   235,   236,   237,   238,   239,   240,   241,
     242,   243,   150,   151,   152,   153,   154,   155,     0,     0,
       0,     0,     0,     0,     0,   192,   193,   194,   195,   196,
     197,     0,     0,     0,     0,     0,     0,     0,     0,     0,
     227,   228,   229,   230,     0,     0,     0,     0,     0,     0,
       0,     0,   156,   157,   158,   159,   160,   161,   162,   163,
     164,   165,   166,   167,   168,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,   231,   232,
     233,   234,   235,   236,   237,   238,   239,   240,   241,   242,
     243
};

static const short int yycheck[] =
{
       9,    55,    57,    19,    13,    14,    15,    16,    96,    97,
      19,    20,    47,    48,    54,    54,    55,    52,    27,    28,
      54,    19,    55,    57,    33,    70,    71,    36,    83,    83,
      75,    76,    54,    54,    57,     0,    57,    54,    55,    54,
      49,    50,    51,    52,    83,    80,    79,    19,    54,    16,
      54,    57,    91,    92,    93,    95,    95,   311,   312,   313,
      18,    70,    71,   268,   269,   270,    75,    76,    83,    91,
      92,    93,   113,    95,    54,    54,    54,    57,    87,    88,
      95,    60,    91,    92,    93,    94,    95,    96,    97,    47,
      48,    54,    55,    79,    52,    16,   112,   113,   133,   134,
     140,   140,    57,   112,   113,    83,   140,   116,   117,   118,
     119,   120,   121,   122,   123,   124,    80,   140,   140,   140,
      87,    79,    80,   140,    91,   140,   117,   118,   119,   120,
     121,   122,   123,   124,   140,    54,   140,   146,   147,    56,
      51,   150,   151,   152,   153,   154,   155,   156,   157,   158,
     159,   160,   161,   162,   163,   164,   165,   166,   167,   168,
     140,   140,   140,    54,    64,    88,    87,    88,    80,    60,
      91,    54,    83,    80,    57,   133,   134,   140,    51,    79,
     225,   226,   227,   228,   229,   230,   231,   232,   233,   234,
     235,   236,   237,   238,   239,   240,   241,   242,   243,   103,
     104,   105,   106,   212,    92,    93,    94,    95,    96,    97,
      83,    51,    79,    80,   223,    51,   225,   226,   227,   228,
     229,   230,   231,   232,   233,   234,   235,   236,   237,   238,
     239,   240,   241,   242,   243,    59,    64,    54,   138,   139,
     135,   136,    80,    83,   253,   135,   136,    83,    54,   140,
      54,    79,   261,   262,   263,   264,    60,   140,   267,   268,
     269,   270,   271,   272,   273,   274,   275,   276,   277,   278,
     279,   280,   281,   282,   283,   284,   285,   286,   287,   320,
     321,   322,   323,   324,   325,   326,   327,   328,   329,   330,
     331,   332,   135,   136,   310,   133,   134,    94,   135,   136,
     267,   310,   311,   312,   313,   314,   315,   316,   317,   318,
     319,   320,   321,   322,   323,   324,   325,   326,   327,   328,
     329,   330,   331,   332,   340,   316,   317,   318,   319,   338,
     253,   340,   253,   342,   343,   344,   140,   140,    51,   348,
      54,   350,   351,   135,   136,    56,   267,   268,   269,   270,
     271,   272,   275,   276,   277,   278,   279,   280,   281,   282,
     283,   284,   285,   286,   287,    54,   291,    54,   293,   378,
      83,   338,   381,   261,   262,   263,   264,    66,    52,    66,
      51,    51,    56,    89,   309,   273,   274,    61,    62,    63,
      64,    79,    80,    57,    68,    53,    57,    57,    57,   444,
     549,   550,   447,    57,    57,    79,    80,   105,    94,   334,
      54,    54,    83,    83,    78,    67,    90,   338,    78,    78,
      89,    61,    62,    79,    55,    67,    84,    85,    86,    87,
      88,    89,    80,    80,    79,   444,    55,    67,   447,    79,
      80,    66,   542,   543,   544,   545,    67,   547,   548,    55,
      79,   140,   552,   140,    53,   555,   556,   557,    66,   133,
     134,   470,    67,    56,   473,   139,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    79,
     489,    79,    79,   524,    88,    84,    85,    86,    87,    88,
      89,   129,   508,   133,   134,   511,   129,    88,    57,   508,
      79,    57,   511,   470,    79,    57,   473,   130,   131,   132,
     133,   134,   135,   136,    56,   524,   130,   131,   132,   133,
     134,   135,   136,    56,    53,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,   130,   131,
     132,   133,   134,   135,   136,   554,    53,    57,    57,   470,
      56,    79,   473,    57,    46,    46,   565,   131,   132,   133,
     134,   135,   136,   572,    60,   574,   489,    60,    55,   578,
     133,   134,   135,   136,   583,   130,   131,   132,   133,   134,
     135,   136,    83,   628,   131,   132,   133,   134,   135,   136,
      52,   636,    57,    55,    56,   133,   134,   135,   136,    61,
      62,    63,    64,     6,   354,   707,    68,   652,   133,   134,
     135,   136,   621,   133,   134,   135,   136,    79,    80,   628,
     629,   133,   134,   135,   136,   634,   635,   636,    90,   638,
     639,   640,   704,   706,   672,   644,   645,   669,   350,   344,
       9,   351,   343,   652,    13,    14,    15,    16,   339,   622,
      19,    20,   621,   628,   271,   664,   272,   666,    27,    28,
     315,   670,   629,   672,    33,   314,   634,    36,   408,   714,
     629,   133,   134,   130,   131,   132,   133,   134,   135,   136,
      49,    50,    51,    52,    84,    85,    86,    87,    88,   698,
     132,   133,   134,   135,   136,   704,    -1,   706,   707,    -1,
      -1,    70,    71,    -1,   713,   714,    75,    76,   629,    -1,
     719,   131,   132,   133,   134,   135,   136,    -1,    87,    88,
      -1,    -1,    91,    92,    93,    94,    95,    96,    97,    53,
     124,   125,   126,   127,   128,   129,   130,   131,   132,   133,
     134,   135,   136,   112,   113,    55,    -1,   116,   117,   118,
     119,   120,   121,   122,   123,   124,    -1,    -1,    55,    -1,
      84,    85,    86,    87,    88,    89,   131,   132,   133,   134,
     135,   136,   131,   132,   133,   134,   135,   136,   147,    -1,
      -1,   150,   151,   152,   153,   154,   155,   156,   157,   158,
     159,   160,   161,   162,   163,   164,   165,   166,   167,   168,
     124,   125,   126,   127,   128,   129,   130,   131,   132,   133,
     134,   135,   136,    -1,   124,   125,   126,   127,   128,   129,
     130,   131,   132,   133,   134,   135,   136,   124,   125,   126,
     127,   128,   129,   130,   131,   132,   133,   134,   135,   136,
      -1,    -1,    -1,   212,    84,    85,    86,    87,    88,   132,
     133,   134,   135,   136,   223,    53,   225,   226,   227,   228,
     229,   230,   231,   232,   233,   234,   235,   236,   237,   238,
     239,   240,   241,   242,   243,   132,   133,   134,   135,   136,
      -1,    -1,    -1,    -1,   253,    -1,    84,    85,    86,    87,
      88,    89,   261,   262,   263,   264,    -1,    -1,   267,   268,
     269,   270,   271,   272,   273,   274,   275,   276,   277,   278,
     279,   280,   281,   282,   283,   284,   285,   286,   287,   132,
     133,   134,   135,   136,    -1,    -1,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    -1,
      -1,   310,   311,   312,   313,   314,   315,   316,   317,   318,
     319,   320,   321,   322,   323,   324,   325,   326,   327,   328,
     329,   330,   331,   332,    53,    -1,    -1,    -1,    -1,   338,
      -1,   340,    -1,   342,   343,   344,    -1,    -1,    -1,   348,
      -1,   350,   351,    53,   132,   133,   134,   135,   136,    -1,
      -1,    -1,    -1,    -1,    -1,    84,    85,    86,    87,    88,
      89,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,   378,
      -1,    -1,   381,    -1,    84,    85,    86,    87,    88,    89,
      -1,    52,    -1,    -1,    -1,    56,    -1,    -1,    -1,    -1,
      61,    62,    -1,    64,    -1,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    79,    80,
      53,    -1,    -1,    -1,   124,   125,   126,   127,   128,   129,
     130,   131,   132,   133,   134,   135,   136,    52,    -1,    -1,
      89,    56,    -1,    -1,    -1,   444,    61,    62,   447,    64,
      -1,    84,    85,    86,    87,    88,    89,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    79,    80,    -1,    -1,    -1,    -1,
      -1,   470,   133,   134,   473,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    -1,    -1,
     489,   124,   125,   126,   127,   128,   129,   130,   131,   132,
     133,   134,   135,   136,    -1,    -1,    -1,    -1,    -1,   508,
      -1,    -1,   511,    -1,    53,    -1,    -1,    -1,   133,   134,
      -1,    -1,    -1,    -1,    -1,   524,    -1,    53,   124,   125,
     126,   127,   128,   129,   130,   131,   132,   133,   134,   135,
     136,    -1,    -1,    -1,    -1,    84,    85,    86,    87,    88,
      89,    -1,    -1,    -1,    -1,   554,    -1,    -1,    84,    85,
      86,    87,    88,    89,    -1,    -1,   565,    -1,    -1,    -1,
      -1,    -1,    -1,   572,    -1,   574,    -1,    -1,    -1,   578,
      -1,    -1,    -1,    -1,   583,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,   124,   125,
     126,   127,   128,   129,   130,   131,   132,   133,   134,   135,
     136,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,   621,    -1,    -1,    -1,    -1,    -1,    -1,   628,
     629,    -1,    -1,    -1,    -1,   634,   635,   636,    -1,   638,
     639,   640,    -1,    -1,    -1,   644,   645,    -1,    -1,    -1,
       9,    89,    11,   652,    13,    14,    15,    16,    -1,    -1,
      19,    20,    -1,    -1,    -1,   664,    -1,    -1,    27,    28,
      -1,   670,    -1,    -1,    33,    -1,    -1,    36,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    44,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,   698,
      -1,    -1,    -1,    -1,    -1,   704,    -1,    -1,   707,    -1,
      -1,    70,    71,    -1,   713,   714,    75,    76,    -1,    -1,
     719,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    87,    88,
      -1,    -1,    91,    92,    93,    94,    95,    96,    97,    52,
      -1,    -1,    -1,    56,    -1,    -1,    -1,    -1,    61,    62,
      63,    64,    -1,   112,   113,    68,    -1,   116,   117,   118,
     119,   120,   121,   122,   123,   124,    79,    80,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    90,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,   147,    -1,
      -1,   150,   151,   152,   153,   154,   155,   156,   157,   158,
     159,   160,   161,   162,   163,   164,   165,   166,   167,   168,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
     133,   134,    -1,     1,    -1,     3,    -1,     5,    -1,     7,
       8,   124,   125,   126,   127,   128,   129,   130,   131,   132,
     133,   134,   135,   136,    -1,    -1,    -1,    -1,    -1,    27,
      28,    -1,    -1,   212,    -1,    -1,    34,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,   223,    -1,   225,   226,   227,   228,
     229,   230,   231,   232,   233,   234,   235,   236,   237,   238,
     239,   240,   241,   242,   243,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,   253,    73,    74,    75,    76,    77,
      89,    -1,   261,   262,   263,   264,    -1,    -1,   267,   268,
     269,   270,   271,   272,   273,   274,   275,   276,   277,   278,
     279,   280,   281,   282,   283,   284,   285,   286,   287,    -1,
      -1,    -1,    -1,    -1,    -1,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    -1,    -1,
      -1,   310,   311,   312,   313,   314,   315,   316,   317,   318,
     319,   320,   321,   322,   323,   324,   325,   326,   327,   328,
     329,   330,   331,   332,    -1,    -1,    -1,    -1,    -1,   338,
      -1,   340,    -1,   342,   343,   344,    -1,    -1,    -1,   348,
      -1,   350,   351,    -1,   353,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    52,    -1,
      -1,    -1,    56,    -1,    -1,    -1,    -1,    61,    62,   378,
      64,    -1,   381,    -1,    68,    -1,     9,    -1,    -1,    -1,
      -1,    -1,    15,    -1,    -1,    79,    80,    20,    -1,    -1,
      -1,    -1,    -1,    -1,    27,    28,    90,    -1,    -1,   408,
      33,    -1,    -1,    36,    -1,    99,   100,   101,   102,    86,
      87,    88,    89,   107,   108,   109,   110,   111,   112,   113,
     114,   124,   125,   126,   127,   128,   129,   130,   131,   132,
     133,   134,   135,   136,    -1,   444,    -1,    -1,   447,   133,
     134,    -1,    -1,    -1,    -1,    -1,    -1,   124,   125,   126,
     127,   128,   129,   130,   131,   132,   133,   134,   135,   136,
      -1,   470,    -1,    -1,   473,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    52,    -1,    -1,    -1,    56,    -1,    -1,
     489,    -1,    61,    62,    -1,    64,    -1,    -1,    -1,    68,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,   508,
      79,    80,   511,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    90,    -1,    -1,   147,   524,    -1,   150,   151,   152,
     153,   154,   155,   156,   157,   158,   159,   160,   161,   162,
     163,   164,   165,   166,   167,   168,   115,   116,   117,   118,
     119,   120,   121,    -1,    -1,   554,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,   562,   133,   134,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,   583,    -1,    -1,    -1,    -1,   212,
      -1,    -1,    -1,    52,    -1,    -1,    -1,    56,    -1,    -1,
     223,    -1,    61,    62,    -1,    64,    -1,    -1,    -1,    68,
      -1,    -1,    -1,    -1,    -1,    -1,   615,    10,    -1,    -1,
      79,    80,   621,    -1,    -1,    18,    -1,    -1,    -1,   628,
     629,    90,    -1,    -1,    -1,   634,   635,   636,    -1,    -1,
      -1,   640,    -1,   642,   643,   644,   645,    -1,   107,   108,
      43,    44,    -1,   652,    -1,    48,   115,   116,   117,    -1,
      -1,    -1,    55,    56,    57,    58,    59,    60,    52,    -1,
      -1,    -1,    56,    -1,   133,   134,    -1,    61,    62,    -1,
      64,    -1,    -1,    -1,    68,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    79,    80,    -1,    -1,   698,
      -1,    -1,    -1,    -1,    -1,    -1,    90,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,   713,   714,    -1,    -1,    -1,   342,
     719,    -1,    -1,   107,   108,   348,    -1,   350,   351,    -1,
      -1,   115,   116,   117,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,   133,
     134,    -1,    -1,    -1,    -1,   378,    -1,    -1,   381,    -1,
      -1,    -1,    55,    21,    22,    23,    24,    -1,    26,    27,
      28,    29,    30,    31,    32,    33,    34,    35,    36,    37,
      38,    39,    -1,    41,   177,    -1,   179,   180,   181,   182,
     183,    84,    85,    86,    87,    88,    89,   190,    -1,   192,
     193,   194,   195,   196,   197,   198,   199,   200,   201,   202,
     203,   204,   205,   206,   207,   208,   209,   210,   211,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    55,    -1,
      -1,   124,   125,   126,   127,   128,   129,   130,   131,   132,
     133,   134,   135,   136,    55,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    84,    85,    86,
      87,    88,    89,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    84,    85,    86,    87,    88,    89,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,   288,   289,   124,   125,   126,
     127,   128,   129,   130,   131,   132,   133,   134,   135,   136,
      55,    -1,    -1,   124,   125,   126,   127,   128,   129,   130,
     131,   132,   133,   134,   135,   136,    86,    87,    88,    89,
      -1,   554,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    84,
      85,    86,    87,    88,    89,    -1,    -1,    -1,   341,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
     583,    -1,    -1,    55,   124,   125,   126,   127,   128,   129,
     130,   131,   132,   133,   134,   135,   136,    -1,    57,   124,
     125,   126,   127,   128,   129,   130,   131,   132,   133,   134,
     135,   136,    84,    85,    86,    87,    88,    89,   621,    78,
      -1,    -1,    -1,    -1,    -1,    84,    85,    86,    87,    88,
      89,    -1,   635,    -1,   407,    -1,    -1,   640,   411,    -1,
      -1,   644,   645,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    66,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      57,    -1,    -1,    -1,    -1,   698,    84,    85,    86,    87,
      88,    89,    -1,    57,    -1,    -1,    -1,    -1,    -1,    -1,
     713,    78,    -1,    -1,    -1,    -1,   719,    84,    85,    86,
      87,    88,    89,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      84,    85,    86,    87,    88,    89,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    57,   124,   125,   126,
     127,   128,   129,   130,   131,   132,   133,   134,   135,   136,
     124,   125,   126,   127,   128,   129,   130,   131,   132,   133,
     134,   135,   136,    84,    85,    86,    87,    88,    89,    57,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
     573,    -1,   575,    -1,    -1,    -1,    -1,    -1,    -1,    57,
      -1,    -1,    -1,    -1,   587,   588,    84,    85,    86,    87,
      88,    89,    -1,   124,   125,   126,   127,   128,   129,   130,
     131,   132,   133,   134,   135,   136,    84,    85,    86,    87,
      88,    89,    57,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
     623,    -1,   625,    -1,    -1,    -1,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    84,
      85,    86,    87,    88,    89,    57,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    -1,
      -1,    -1,    -1,    -1,    -1,    57,    -1,    -1,    -1,    -1,
      -1,    -1,    84,    85,    86,    87,    88,    89,    57,   124,
     125,   126,   127,   128,   129,   130,   131,   132,   133,   134,
     135,   136,    84,    85,    86,    87,    88,    89,    57,    -1,
      -1,    -1,    -1,    -1,    -1,    84,    85,    86,    87,    88,
      89,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,    84,    85,    86,    87,    88,
      89,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    -1,    -1,
      66,    -1,    -1,    -1,    -1,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    84,    85,
      86,    87,    88,    89,    66,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    84,    85,    86,    87,    88,    89,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,   124,   125,
     126,   127,   128,   129,   130,   131,   132,   133,   134,   135,
     136,    83,    84,    85,    86,    87,    88,    89,    -1,    -1,
      -1,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,    83,    84,    85,    86,    87,
      88,    89,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,    83,    84,    85,    86,    87,
      88,    89,    -1,    -1,    -1,    -1,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,    84,
      85,    86,    87,    88,    89,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    98,    84,    85,    86,    87,    88,    89,
     105,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    98,    84,
      85,    86,    87,    88,    89,   105,    -1,    -1,    -1,   124,
     125,   126,   127,   128,   129,   130,   131,   132,   133,   134,
     135,   136,    -1,    -1,   124,   125,   126,   127,   128,   129,
     130,   131,   132,   133,   134,   135,   136,    -1,    -1,   124,
     125,   126,   127,   128,   129,   130,   131,   132,   133,   134,
     135,   136,    84,    85,    86,    87,    88,    89,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    84,    85,    86,    87,    88,
      89,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      86,    87,    88,    89,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,   124,   125,   126,   127,   128,   129,   130,   131,
     132,   133,   134,   135,   136,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,   124,   125,
     126,   127,   128,   129,   130,   131,   132,   133,   134,   135,
     136
};

/* YYSTOS[STATE-NUM] -- The (internal number of the) accessing
   symbol of state STATE-NUM.  */
static const unsigned char yystos[] =
{
       0,   142,   143,   144,     0,    19,   145,   146,     1,     3,
       5,     7,     8,    27,    28,    34,    73,    74,    75,    76,
      77,   225,   226,    79,   147,   146,    57,    52,    56,    61,
      62,    63,    64,    68,    79,    80,    90,   133,   134,   161,
     162,   192,   194,    52,    56,    61,    62,    68,    90,    99,
     100,   101,   102,   107,   108,   109,   110,   111,   112,   113,
     114,   161,   162,   192,   200,   215,   192,    80,   227,   228,
      52,    56,    61,    62,    63,    68,    90,   139,   161,   162,
     175,   192,   197,   171,   194,   180,   194,    52,    56,    61,
      62,    68,    90,   107,   108,   115,   116,   117,   161,   162,
     192,   211,   212,   213,   214,   215,   217,   219,    96,    97,
     190,   200,    52,    56,    61,    62,    68,    90,   115,   116,
     117,   118,   119,   120,   121,   161,   162,   192,   203,   204,
     205,   206,   207,   209,   194,    56,   149,   194,   195,   194,
      54,   194,   196,   194,    80,    80,    59,    54,   140,    57,
      84,    85,    86,    87,    88,    89,   124,   125,   126,   127,
     128,   129,   130,   131,   132,   133,   134,   135,   136,   200,
     201,   192,   200,   216,   200,   202,   200,   161,   162,   161,
     161,   161,    54,    54,   200,   200,   200,   200,   200,   200,
      95,    57,    84,    85,    86,    87,    88,    89,   124,   125,
     126,   127,   128,   129,   130,   131,   132,   133,   134,   135,
     136,    94,    60,   140,    57,   140,   197,   198,   197,    54,
     197,   199,   197,    56,    57,    84,    85,    86,    87,    88,
      89,   124,   125,   126,   127,   128,   129,   130,   131,   132,
     133,   134,   135,   136,    57,    57,   211,   220,   192,   211,
     219,   211,   218,    56,   192,   217,   217,   217,   217,   217,
     217,    91,    92,    93,    95,    57,    78,    84,    85,    86,
      87,    88,    89,   105,    94,   124,   125,   126,   127,   128,
     129,   130,   131,   132,   133,   134,   135,   136,    54,    54,
      57,    78,    57,    78,   203,   210,   203,   209,   203,   208,
     207,   207,   207,   207,   207,   207,   207,   207,    57,    78,
      84,    85,    86,    87,    88,    89,   103,   104,   105,   106,
     124,   125,   126,   127,   128,   129,   130,   131,   132,   133,
     134,   135,   136,    57,    78,    55,    79,   148,    21,    22,
      23,    24,    26,    27,    28,    29,    30,    31,    32,    33,
      34,    35,    36,    37,    38,    39,    41,   150,   151,   153,
     154,   165,   170,   172,   174,   176,   179,   181,   183,   185,
     186,   187,   188,   189,   221,   222,   223,    51,    83,    55,
      79,    66,    67,   162,   194,    79,    80,   194,   194,   194,
     194,   194,   194,   194,   194,   194,   194,   194,   194,   194,
     194,   194,   194,   194,   194,   194,    51,    83,    83,    55,
      55,    66,    67,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     200,   200,   200,   200,   200,   200,   200,   200,   200,   200,
     194,    80,    80,    51,    83,    55,    79,    66,    67,   194,
     197,   197,   197,   197,   197,   197,   197,   197,   197,   197,
     197,   197,   197,   197,   197,   197,   197,   197,   197,    51,
      83,    55,    55,    66,    67,   217,   217,   217,   217,    79,
     169,   211,   212,   212,   212,   213,   214,   217,   217,    56,
     219,   219,   219,   219,   219,   219,   219,   219,   219,   219,
     219,   219,   219,   200,   200,   169,   169,    51,    83,    55,
      55,    66,    67,   169,   203,   204,   204,   204,   205,   206,
     207,   207,   207,   207,    56,   209,   209,   209,   209,   209,
     209,   209,   209,   209,   209,   209,   209,   209,   169,    55,
      83,   211,   190,   203,   200,   173,   194,   175,   171,   177,
     156,   155,   182,   194,    56,   184,   180,   173,    79,   192,
     224,   155,   166,    79,   194,   129,   194,    53,   200,   192,
     216,   200,    98,   105,    98,   105,    57,   197,   129,   197,
      55,   211,   211,    54,    57,   140,   219,    83,    83,    57,
      57,   203,   203,    57,   209,    57,    79,    57,   152,   152,
     152,   152,   152,   152,   152,    79,   191,   191,   191,   152,
     194,   152,   152,   152,    57,    83,   138,   139,   167,   192,
     161,    57,    57,   161,   200,   161,   200,   161,    57,    57,
     194,    79,   200,   200,    57,    54,    60,   140,    66,    66,
      83,   192,    56,    56,    60,    53,   196,   202,   200,    53,
     200,    53,    53,   199,   218,    53,    53,    53,   208,   194,
     178,   197,    79,    80,    47,    48,    52,   158,   161,    18,
      47,    48,    52,    79,   157,   161,   163,   194,   192,   192,
     194,   194,    53,    53,   197,    53,    57,   161,    61,    62,
      79,   159,   160,   162,    57,   163,   161,   159,    56,    57,
      55,    55,    55,    57,    46,    51,    83,    46,    51,    55,
     164,   193,   194,    60,    60,   158,   160,   157,    55,    83,
     194,   168,   197,   194,    57,    57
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
#line 152 "./src/parser/grammar.y"
    { 
                  if(parse_command_flag) {
		    yyerror("MODULE definition when command expected");
		    YYERROR;
		  }
                }
    break;

  case 3:
#line 158 "./src/parser/grammar.y"
    {parse_tree = (yyvsp[0].node);}
    break;

  case 4:
#line 159 "./src/parser/grammar.y"
    { 
                  if(! parse_command_flag) {
		    yyerror("command found in an SMV file");
		    YYERROR;
		  }
                }
    break;

  case 5:
#line 165 "./src/parser/grammar.y"
    {parse_tree_int = (yyvsp[0].node);}
    break;

  case 6:
#line 172 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), Nil);}
    break;

  case 7:
#line 173 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), (yyvsp[-1].node));}
    break;

  case 8:
#line 175 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODULE, (yyvsp[-1].node), (yyvsp[0].node));}
    break;

  case 9:
#line 177 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[0].node), Nil);}
    break;

  case 10:
#line 178 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[-2].node), Nil);}
    break;

  case 11:
#line 179 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[-3].node), (yyvsp[-1].node));}
    break;

  case 12:
#line 181 "./src/parser/grammar.y"
    {(yyval.node) = cons(find_atom((yyvsp[0].node)), Nil);}
    break;

  case 13:
#line 182 "./src/parser/grammar.y"
    {(yyval.node) = cons(find_atom((yyvsp[0].node)), (yyvsp[-2].node));}
    break;

  case 14:
#line 187 "./src/parser/grammar.y"
    {(yyval.node) = Nil;}
    break;

  case 15:
#line 188 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), (yyvsp[-1].node));}
    break;

  case 35:
#line 212 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ISA, (yyvsp[0].node), Nil);}
    break;

  case 38:
#line 223 "./src/parser/grammar.y"
    {(yyval.node) = new_node(VAR, (yyvsp[0].node), Nil);}
    break;

  case 39:
#line 225 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IVAR, (yyvsp[0].node), Nil);}
    break;

  case 40:
#line 227 "./src/parser/grammar.y"
    {(yyval.node) = Nil;}
    break;

  case 41:
#line 228 "./src/parser/grammar.y"
    {(yyval.node) = cons(new_node(COLON, (yyvsp[-3].node), (yyvsp[-1].node)), (yyvsp[-4].node));}
    break;

  case 42:
#line 230 "./src/parser/grammar.y"
    {(yyval.node) = Nil;}
    break;

  case 43:
#line 231 "./src/parser/grammar.y"
    {(yyval.node) = cons(new_node(COLON, (yyvsp[-3].node), (yyvsp[-1].node)), (yyvsp[-4].node));}
    break;

  case 44:
#line 233 "./src/parser/grammar.y"
    {(yyval.node) = new_node(BOOLEAN, Nil, Nil);}
    break;

  case 46:
#line 235 "./src/parser/grammar.y"
    {(yyval.node) = new_node(SCALAR, (yyvsp[-1].node), Nil);}
    break;

  case 47:
#line 236 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ARRAY, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 49:
#line 238 "./src/parser/grammar.y"
    {(yyval.node) = new_node(PROCESS, (yyvsp[0].node), Nil);}
    break;

  case 50:
#line 240 "./src/parser/grammar.y"
    {(yyval.node) = new_node(BOOLEAN, Nil, Nil);}
    break;

  case 52:
#line 242 "./src/parser/grammar.y"
    {(yyval.node) = new_node(SCALAR, (yyvsp[-1].node), Nil);}
    break;

  case 53:
#line 243 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ARRAY, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 54:
#line 245 "./src/parser/grammar.y"
    {(yyval.node) = cons(find_atom((yyvsp[0].node)), Nil);}
    break;

  case 55:
#line 246 "./src/parser/grammar.y"
    {(yyval.node) = cons(find_atom((yyvsp[0].node)), (yyvsp[-2].node));}
    break;

  case 60:
#line 253 "./src/parser/grammar.y"
    {(yyval.node) = new_node(TWODOTS, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 62:
#line 256 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[0].node); }
    break;

  case 63:
#line 257 "./src/parser/grammar.y"
    {node_int_setcar((yyvsp[0].node), -(node_get_int((yyvsp[0].node)))); (yyval.node) = (yyvsp[0].node);}
    break;

  case 64:
#line 259 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[0].node), Nil);}
    break;

  case 65:
#line 260 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[-2].node), Nil);}
    break;

  case 66:
#line 261 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MODTYPE, (yyvsp[-3].node), (yyvsp[-1].node));}
    break;

  case 68:
#line 267 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ASSIGN, (yyvsp[0].node), Nil);}
    break;

  case 69:
#line 269 "./src/parser/grammar.y"
    {(yyval.node) = Nil;}
    break;

  case 70:
#line 270 "./src/parser/grammar.y"
    {(yyval.node) = new_node(AND, (yyvsp[-1].node), (yyvsp[0].node));}
    break;

  case 71:
#line 273 "./src/parser/grammar.y"
    {(yyval.node) = new_node(EQDEF, (yyvsp[-3].node), (yyvsp[-1].node));}
    break;

  case 72:
#line 275 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EQDEF, new_node(SMALLINIT, (yyvsp[-4].node), Nil), (yyvsp[-1].node));}
    break;

  case 73:
#line 277 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EQDEF, new_node(NEXT, (yyvsp[-4].node), Nil), (yyvsp[-1].node));}
    break;

  case 75:
#line 282 "./src/parser/grammar.y"
    { (yyval.node) = find_atom((yyvsp[0].node)); }
    break;

  case 76:
#line 283 "./src/parser/grammar.y"
    { (yyval.node) = find_node(DOT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 77:
#line 284 "./src/parser/grammar.y"
    { (yyval.node) = find_node(ARRAY, (yyvsp[-3].node), (yyvsp[-1].node)); }
    break;

  case 78:
#line 288 "./src/parser/grammar.y"
    {(yyval.node) = new_node(INIT, (yyvsp[-1].node), Nil);}
    break;

  case 80:
#line 292 "./src/parser/grammar.y"
    {(yyval.node) = new_node(INVAR, (yyvsp[-1].node), Nil);}
    break;

  case 82:
#line 296 "./src/parser/grammar.y"
    {(yyval.node) = new_node(TRANS, (yyvsp[-1].node), Nil);}
    break;

  case 84:
#line 302 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DEFINE, (yyvsp[0].node), Nil);}
    break;

  case 85:
#line 304 "./src/parser/grammar.y"
    {(yyval.node) = Nil;}
    break;

  case 86:
#line 305 "./src/parser/grammar.y"
    {(yyval.node) = cons(new_node(EQDEF, (yyvsp[-3].node), (yyvsp[-1].node)), (yyvsp[-4].node));}
    break;

  case 88:
#line 311 "./src/parser/grammar.y"
    {(yyval.node) = new_node(JUSTICE, (yyvsp[-1].node), Nil);}
    break;

  case 90:
#line 316 "./src/parser/grammar.y"
    {(yyval.node) = new_node(JUSTICE, (yyvsp[-1].node), Nil);}
    break;

  case 92:
#line 321 "./src/parser/grammar.y"
    {(yyval.node) = new_node(COMPASSION, (yyvsp[-1].node), Nil);}
    break;

  case 93:
#line 323 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[-3].node),(yyvsp[-1].node));}
    break;

  case 94:
#line 327 "./src/parser/grammar.y"
    {(yyval.node) = new_node(SPEC, (yyvsp[-1].node), Nil);}
    break;

  case 95:
#line 330 "./src/parser/grammar.y"
    {(yyval.node) = new_node(LTLSPEC, (yyvsp[-1].node), Nil);}
    break;

  case 96:
#line 333 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ECKLSPEC, (yyvsp[-1].node), Nil);}
    break;

  case 97:
#line 336 "./src/parser/grammar.y"
    {(yyval.node) = new_node(INVARSPEC, (yyvsp[-1].node), Nil);}
    break;

  case 98:
#line 339 "./src/parser/grammar.y"
    {(yyval.node) = new_node(COMPUTE, (yyvsp[-1].node), Nil);}
    break;

  case 99:
#line 341 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MINU, (yyvsp[-3].node), (yyvsp[-1].node)); }
    break;

  case 100:
#line 342 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MAXU, (yyvsp[-3].node), (yyvsp[-1].node)); }
    break;

  case 102:
#line 351 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DOT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 103:
#line 352 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DOT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 104:
#line 353 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ARRAY, (yyvsp[-3].node), (yyvsp[-1].node));}
    break;

  case 106:
#line 356 "./src/parser/grammar.y"
    {(yyval.node) = new_node(SELF,Nil,Nil);}
    break;

  case 107:
#line 357 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DOT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 108:
#line 358 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DOT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 109:
#line 359 "./src/parser/grammar.y"
    {(yyval.node) = new_node(ARRAY, (yyvsp[-3].node), (yyvsp[-1].node));}
    break;

  case 110:
#line 364 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node),Nil);}
    break;

  case 111:
#line 365 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), (yyvsp[-2].node));}
    break;

  case 117:
#line 372 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 118:
#line 373 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IMPLIES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 119:
#line 374 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IFF, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 120:
#line 375 "./src/parser/grammar.y"
    { (yyval.node) = new_node(OR,(yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 121:
#line 376 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XOR,(yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 122:
#line 377 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XNOR,(yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 123:
#line 378 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AND, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 124:
#line 379 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOT, (yyvsp[0].node), Nil); }
    break;

  case 125:
#line 380 "./src/parser/grammar.y"
    { (yyval.node) = new_node(PLUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 126:
#line 381 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MINUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 127:
#line 382 "./src/parser/grammar.y"
    { (yyval.node) = new_node(TIMES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 128:
#line 383 "./src/parser/grammar.y"
    { (yyval.node) = new_node(DIVIDE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 129:
#line 384 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MOD, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 130:
#line 385 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 131:
#line 386 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOTEQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 132:
#line 387 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 133:
#line 388 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 134:
#line 389 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 135:
#line 390 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 136:
#line 391 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 137:
#line 392 "./src/parser/grammar.y"
    { (yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 138:
#line 393 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SETIN, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 139:
#line 394 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 140:
#line 396 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SIGMA, new_node(EQUAL, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node)); }
    break;

  case 141:
#line 398 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 142:
#line 399 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 143:
#line 401 "./src/parser/grammar.y"
    {(yyval.node)=new_node(TRUEEXP, Nil, Nil);}
    break;

  case 144:
#line 403 "./src/parser/grammar.y"
    {
	          (yyval.node) = new_node(CASE, new_node(COLON, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node));
	        }
    break;

  case 150:
#line 418 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NEXT, (yyvsp[-1].node), Nil); }
    break;

  case 151:
#line 419 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 152:
#line 420 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IMPLIES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 153:
#line 421 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IFF, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 154:
#line 422 "./src/parser/grammar.y"
    { (yyval.node) = new_node(OR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 155:
#line 423 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XOR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 156:
#line 424 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XNOR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 157:
#line 425 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AND, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 158:
#line 426 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOT, (yyvsp[0].node), Nil); }
    break;

  case 159:
#line 427 "./src/parser/grammar.y"
    { (yyval.node) = new_node(PLUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 160:
#line 428 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MINUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 161:
#line 429 "./src/parser/grammar.y"
    { (yyval.node) = new_node(TIMES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 162:
#line 430 "./src/parser/grammar.y"
    { (yyval.node) = new_node(DIVIDE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 163:
#line 431 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MOD, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 164:
#line 432 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 165:
#line 433 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOTEQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 166:
#line 434 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 167:
#line 435 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 168:
#line 436 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 169:
#line 437 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 170:
#line 438 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 171:
#line 439 "./src/parser/grammar.y"
    { (yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 172:
#line 440 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SETIN, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 173:
#line 441 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 174:
#line 443 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SIGMA, new_node(EQUAL, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node)); }
    break;

  case 175:
#line 445 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 176:
#line 446 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 177:
#line 448 "./src/parser/grammar.y"
    {(yyval.node)=new_node(TRUEEXP, Nil, Nil);}
    break;

  case 178:
#line 450 "./src/parser/grammar.y"
    {
	          (yyval.node) = new_node(CASE, new_node(COLON, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node));
	        }
    break;

  case 184:
#line 468 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 185:
#line 469 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IMPLIES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 186:
#line 470 "./src/parser/grammar.y"
    { (yyval.node) = new_node(IFF, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 187:
#line 471 "./src/parser/grammar.y"
    { (yyval.node) = new_node(OR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 188:
#line 472 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XOR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 189:
#line 473 "./src/parser/grammar.y"
    { (yyval.node) = new_node(XNOR, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 190:
#line 474 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AND, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 191:
#line 475 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOT, (yyvsp[0].node), Nil); }
    break;

  case 192:
#line 476 "./src/parser/grammar.y"
    { (yyval.node) = new_node(PLUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 193:
#line 477 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MINUS, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 194:
#line 478 "./src/parser/grammar.y"
    { (yyval.node) = new_node(TIMES, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 195:
#line 479 "./src/parser/grammar.y"
    { (yyval.node) = new_node(DIVIDE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 196:
#line 480 "./src/parser/grammar.y"
    { (yyval.node) = new_node(MOD, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 197:
#line 481 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 198:
#line 482 "./src/parser/grammar.y"
    { (yyval.node) = new_node(NOTEQUAL, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 199:
#line 483 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 200:
#line 484 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GT, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 201:
#line 485 "./src/parser/grammar.y"
    { (yyval.node) = new_node(LE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 202:
#line 486 "./src/parser/grammar.y"
    { (yyval.node) = new_node(GE, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 203:
#line 487 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 204:
#line 488 "./src/parser/grammar.y"
    { (yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 205:
#line 489 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SETIN, (yyvsp[-2].node), (yyvsp[0].node)); }
    break;

  case 206:
#line 490 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 207:
#line 493 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EX, (yyvsp[0].node), Nil); }
    break;

  case 208:
#line 494 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AX, (yyvsp[0].node), Nil); }
    break;

  case 209:
#line 495 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EF, (yyvsp[0].node), Nil); }
    break;

  case 210:
#line 496 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AF, (yyvsp[0].node), Nil); }
    break;

  case 211:
#line 497 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EG, (yyvsp[0].node), Nil); }
    break;

  case 212:
#line 498 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AG, (yyvsp[0].node), Nil); }
    break;

  case 213:
#line 499 "./src/parser/grammar.y"
    { (yyval.node) = new_node(AU, (yyvsp[-3].node), (yyvsp[-1].node)); }
    break;

  case 214:
#line 500 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EU, (yyvsp[-3].node), (yyvsp[-1].node)); }
    break;

  case 215:
#line 502 "./src/parser/grammar.y"
    { (yyval.node) = new_node(ABU, new_node(AU, (yyvsp[-4].node), (yyvsp[-1].node)), (yyvsp[-2].node)); }
    break;

  case 216:
#line 504 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EBU, new_node(EU, (yyvsp[-4].node), (yyvsp[-1].node)), (yyvsp[-2].node)); }
    break;

  case 217:
#line 505 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EBF, (yyvsp[0].node), (yyvsp[-1].node)); }
    break;

  case 218:
#line 506 "./src/parser/grammar.y"
    { (yyval.node) = new_node(ABF, (yyvsp[0].node), (yyvsp[-1].node)); }
    break;

  case 219:
#line 507 "./src/parser/grammar.y"
    { (yyval.node) = new_node(EBG, (yyvsp[0].node), (yyvsp[-1].node)); }
    break;

  case 220:
#line 508 "./src/parser/grammar.y"
    { (yyval.node) = new_node(ABG, (yyvsp[0].node), (yyvsp[-1].node)); }
    break;

  case 221:
#line 509 "./src/parser/grammar.y"
    {(yyval.node) = new_node(KNOW, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 222:
#line 510 "./src/parser/grammar.y"
    {(yyval.node) = new_node(CKNOW, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 223:
#line 512 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 224:
#line 513 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 225:
#line 515 "./src/parser/grammar.y"
    {(yyval.node)=new_node(TRUEEXP, Nil, Nil);}
    break;

  case 226:
#line 517 "./src/parser/grammar.y"
    {
	          (yyval.node) = new_node(CASE, new_node(COLON, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node));
	        }
    break;

  case 227:
#line 523 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 228:
#line 524 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IMPLIES, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 229:
#line 525 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IFF, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 230:
#line 526 "./src/parser/grammar.y"
    {(yyval.node) = new_node(XOR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 231:
#line 527 "./src/parser/grammar.y"
    {(yyval.node) = new_node(XNOR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 232:
#line 529 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 233:
#line 530 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 234:
#line 532 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 235:
#line 533 "./src/parser/grammar.y"
    {(yyval.node) = new_node(AND, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 236:
#line 535 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 237:
#line 536 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNTIL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 238:
#line 537 "./src/parser/grammar.y"
    {(yyval.node) = new_node(SINCE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 239:
#line 539 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOT, new_node(UNTIL, new_node(NOT, (yyvsp[-2].node), Nil), 
                new_node(NOT, (yyvsp[0].node), Nil)), Nil);}
    break;

  case 240:
#line 542 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOT, new_node(SINCE, new_node(NOT, (yyvsp[-2].node), Nil), 
                new_node(NOT, (yyvsp[0].node), Nil)), Nil);}
    break;

  case 241:
#line 545 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOT, (yyvsp[0].node), Nil);}
    break;

  case 242:
#line 546 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_NEXT, (yyvsp[0].node), Nil);}
    break;

  case 243:
#line 547 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_PREC, (yyvsp[0].node), Nil);}
    break;

  case 244:
#line 548 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_NOTPRECNOT, (yyvsp[0].node), Nil);}
    break;

  case 245:
#line 549 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_GLOBAL, (yyvsp[0].node), Nil);}
    break;

  case 246:
#line 550 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_HISTORICAL, (yyvsp[0].node), Nil);}
    break;

  case 247:
#line 551 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_FUTURE, (yyvsp[0].node), Nil);}
    break;

  case 248:
#line 552 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_ONCE, (yyvsp[0].node), Nil);}
    break;

  case 249:
#line 553 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 250:
#line 554 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 252:
#line 558 "./src/parser/grammar.y"
    {(yyval.node)=new_node(TRUEEXP, Nil, Nil);}
    break;

  case 253:
#line 560 "./src/parser/grammar.y"
    {
	          (yyval.node) = new_node(CASE, new_node(COLON, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node));
	        }
    break;

  case 259:
#line 570 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 260:
#line 571 "./src/parser/grammar.y"
    {(yyval.node) = new_node(PLUS, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 261:
#line 572 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MINUS, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 262:
#line 573 "./src/parser/grammar.y"
    {(yyval.node) = new_node(TIMES, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 263:
#line 574 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DIVIDE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 264:
#line 575 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MOD, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 265:
#line 576 "./src/parser/grammar.y"
    {(yyval.node) = new_node(EQUAL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 266:
#line 577 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOTEQUAL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 267:
#line 578 "./src/parser/grammar.y"
    {(yyval.node) = new_node(LT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 268:
#line 579 "./src/parser/grammar.y"
    {(yyval.node) = new_node(GT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 269:
#line 580 "./src/parser/grammar.y"
    {(yyval.node) = new_node(LE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 270:
#line 581 "./src/parser/grammar.y"
    {(yyval.node) = new_node(GE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 271:
#line 582 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 272:
#line 583 "./src/parser/grammar.y"
    { (yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 273:
#line 584 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SETIN, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 274:
#line 586 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 275:
#line 587 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 276:
#line 591 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 277:
#line 592 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IMPLIES, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 278:
#line 593 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IFF, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 279:
#line 594 "./src/parser/grammar.y"
    {(yyval.node) = new_node(XOR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 280:
#line 595 "./src/parser/grammar.y"
    {(yyval.node) = new_node(XNOR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 281:
#line 597 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 282:
#line 598 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OR, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 283:
#line 600 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 284:
#line 601 "./src/parser/grammar.y"
    {(yyval.node) = new_node(AND, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 285:
#line 603 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 286:
#line 604 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNTIL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 287:
#line 605 "./src/parser/grammar.y"
    {(yyval.node) = new_node(KNOW, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 288:
#line 606 "./src/parser/grammar.y"
    {(yyval.node) = new_node(CKNOW, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 289:
#line 607 "./src/parser/grammar.y"
    {(yyval.node) = new_node(BELIEVE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 290:
#line 608 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DESIRE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 291:
#line 609 "./src/parser/grammar.y"
    {(yyval.node) = new_node(INTEND, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 292:
#line 622 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 293:
#line 625 "./src/parser/grammar.y"
    {(yyval.node) = cons(find_atom((yyvsp[0].node)), Nil);}
    break;

  case 294:
#line 626 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[-2].node), find_atom((yyvsp[0].node)));}
    break;

  case 295:
#line 630 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOT, (yyvsp[0].node), Nil);}
    break;

  case 296:
#line 647 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_NEXT, (yyvsp[0].node), Nil);}
    break;

  case 297:
#line 648 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_GLOBAL, (yyvsp[0].node), Nil);}
    break;

  case 298:
#line 649 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OP_FUTURE, (yyvsp[0].node), Nil);}
    break;

  case 299:
#line 651 "./src/parser/grammar.y"
    {(yyval.node) = new_node(EE, (yyvsp[0].node), Nil);}
    break;

  case 300:
#line 652 "./src/parser/grammar.y"
    {(yyval.node) = new_node(AA, (yyvsp[0].node), Nil);}
    break;

  case 301:
#line 667 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 302:
#line 668 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 304:
#line 672 "./src/parser/grammar.y"
    {(yyval.node)=new_node(TRUEEXP, Nil, Nil);}
    break;

  case 305:
#line 674 "./src/parser/grammar.y"
    {
	          (yyval.node) = new_node(CASE, new_node(COLON, (yyvsp[-4].node), (yyvsp[-2].node)), (yyvsp[0].node));
	        }
    break;

  case 311:
#line 684 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[-1].node);}
    break;

  case 312:
#line 685 "./src/parser/grammar.y"
    {(yyval.node) = new_node(PLUS, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 313:
#line 686 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MINUS, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 314:
#line 687 "./src/parser/grammar.y"
    {(yyval.node) = new_node(TIMES, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 315:
#line 688 "./src/parser/grammar.y"
    {(yyval.node) = new_node(DIVIDE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 316:
#line 689 "./src/parser/grammar.y"
    {(yyval.node) = new_node(MOD, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 317:
#line 690 "./src/parser/grammar.y"
    {(yyval.node) = new_node(EQUAL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 318:
#line 691 "./src/parser/grammar.y"
    {(yyval.node) = new_node(NOTEQUAL, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 319:
#line 692 "./src/parser/grammar.y"
    {(yyval.node) = new_node(LT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 320:
#line 693 "./src/parser/grammar.y"
    {(yyval.node) = new_node(GT, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 321:
#line 694 "./src/parser/grammar.y"
    {(yyval.node) = new_node(LE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 322:
#line 695 "./src/parser/grammar.y"
    {(yyval.node) = new_node(GE, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 323:
#line 696 "./src/parser/grammar.y"
    { (yyval.node) = (yyvsp[-1].node); }
    break;

  case 324:
#line 697 "./src/parser/grammar.y"
    { (yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 325:
#line 698 "./src/parser/grammar.y"
    { (yyval.node) = new_node(SETIN, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 326:
#line 701 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 327:
#line 702 "./src/parser/grammar.y"
    {(yyval.node) = new_node(UNION, (yyvsp[-2].node), (yyvsp[0].node));}
    break;

  case 328:
#line 711 "./src/parser/grammar.y"
    {(yyval.node) = new_node(IMPLEMENTS, (yyvsp[0].node), Nil);}
    break;

  case 329:
#line 713 "./src/parser/grammar.y"
    {(yyval.node) = new_node(INPUT, (yyvsp[0].node), Nil);}
    break;

  case 330:
#line 715 "./src/parser/grammar.y"
    {(yyval.node) = new_node(OUTPUT, (yyvsp[-1].node), Nil);}
    break;

  case 331:
#line 717 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), Nil);}
    break;

  case 332:
#line 718 "./src/parser/grammar.y"
    {(yyval.node) = cons((yyvsp[0].node), (yyvsp[-2].node));}
    break;

  case 333:
#line 721 "./src/parser/grammar.y"
    {(yyval.node) = (yyvsp[0].node);}
    break;

  case 334:
#line 722 "./src/parser/grammar.y"
    {return(1);}
    break;

  case 335:
#line 723 "./src/parser/grammar.y"
    {return(1);}
    break;

  case 336:
#line 727 "./src/parser/grammar.y"
    {parse_tree_int = new_node(GOTO, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 337:
#line 729 "./src/parser/grammar.y"
    {parse_tree_int = new_node(LET, new_node(EQDEF, (yyvsp[-3].node), (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 338:
#line 731 "./src/parser/grammar.y"
    {parse_tree_int = new_node(EVAL, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 339:
#line 733 "./src/parser/grammar.y"
    {parse_tree_int = new_node(INIT, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 340:
#line 735 "./src/parser/grammar.y"
    {parse_tree_int = new_node(FAIRNESS, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 341:
#line 737 "./src/parser/grammar.y"
    {parse_tree_int = new_node(TRANS, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 342:
#line 739 "./src/parser/grammar.y"
    {parse_tree_int = new_node(CONSTRAINT, (yyvsp[-1].node), Nil); return(0);}
    break;

  case 343:
#line 741 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(SIMPWFF,
                             new_node(CONTEXT, Nil, (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 344:
#line 745 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(SIMPWFF,
                             new_node(CONTEXT, find_node(DOT, Nil, (yyvsp[-1].node)), (yyvsp[-3].node)), Nil);
                 return(0);}
    break;

  case 345:
#line 750 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(CTLWFF,
                             new_node(CONTEXT, Nil, (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 346:
#line 754 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(CTLWFF,
                             new_node(CONTEXT, find_node(DOT, Nil, (yyvsp[-1].node)), (yyvsp[-3].node)), Nil);
                 return(0);}
    break;

  case 347:
#line 759 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(LTLWFF,
                             new_node(CONTEXT, Nil, (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 348:
#line 763 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(LTLWFF,
                             new_node(CONTEXT, find_node(DOT, Nil, (yyvsp[-1].node)), (yyvsp[-3].node)), Nil);
                 return(0);}
    break;

  case 349:
#line 769 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(ECKLWFF,
                             new_node(CONTEXT, Nil, (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 350:
#line 773 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(ECKLWFF,
                             new_node(CONTEXT, find_node(DOT, Nil, (yyvsp[-1].node)), (yyvsp[-3].node)), Nil);
                 return(0);}
    break;

  case 351:
#line 779 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(COMPWFF,
                             new_node(CONTEXT, Nil, (yyvsp[-1].node)), Nil); return(0);}
    break;

  case 352:
#line 783 "./src/parser/grammar.y"
    {parse_tree_int =
                    new_node(COMPWFF,
                             new_node(CONTEXT, find_node(DOT, Nil, (yyvsp[-1].node)), (yyvsp[-3].node)), Nil);
                 return(0);}
    break;

  case 353:
#line 789 "./src/parser/grammar.y"
    {(yyval.node) = (node_ptr)find_atom((yyvsp[0].node));}
    break;

  case 354:
#line 790 "./src/parser/grammar.y"
    {(yyval.node) = find_node(DOT, (yyvsp[-2].node), (node_ptr)find_atom((yyvsp[0].node)));}
    break;

  case 355:
#line 793 "./src/parser/grammar.y"
    {(yyval.node) = find_node(DOT, (yyvsp[-2].node), (node_ptr)find_atom((yyvsp[0].node)));}
    break;


      default: break;
    }

/* Line 1126 of yacc.c.  */
#line 4053 "obj/grammar.c"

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


#line 797 "./src/parser/grammar.y"


/* Additional source code */
void yyerror(char *s)
{
    extern options_ptr options;
    extern char yytext[];
    
    start_parsing_err();
    fprintf(nusmv_stderr, "at token \"%s\": %s\n", yytext, s);
    if (opt_batch(options)) finish_parsing_err();
}

int yywrap()
{
  return(1);
}

