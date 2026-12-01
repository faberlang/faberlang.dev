# Grammar productions

Every Faber grammar rule, in EBNF, with the words in quotes shown in the
English reader spellings. Rule names and UPPERCASE lexical terminals are the
stable Latin identities. The compiler's own grammar is the authority; this page
is generated from it. Grammar examples are fragments, not standalone programs.
For the short forms the other pages use, read
https://faberlang.dev/agents/grammar.md. The human grammar overview is
https://faberlang.dev/en-US/reference/grammar.html.

```ebnf
# [001] fab_file
fab_file ::= frontmatter program file_section* | toml_section? file_section* faber_section file_section* | program file_section* | faber_test_section file_section* | toml_section? file_section* faber_section file_section* faber_test_section file_section* | toml_section? file_section* faber_test_section file_section* faber_section file_section* | frontmatter faber_test_section file_section* | program file_section* faber_test_section file_section* | faber_test_section file_section* faber_section file_section*
# [002] frontmatter
frontmatter ::= FRONTMATTER_DELIMITER NEWLINE TOML_LINES FRONTMATTER_DELIMITER NEWLINE?
# [003] toml_section
toml_section ::= TOML_MARKER NEWLINE TOML_LINES
# [004] faber_section
faber_section ::= FABER_MARKER NEWLINE program
# [005] faber_test_section
faber_test_section ::= FABER_TEST_MARKER NEWLINE statement*
# [006] file_section
file_section ::= stream_section
# [007] stream_section
stream_section ::= STREAM_MARKER NEWLINE STREAM_LINES
# [008] program
program ::= regio_decl? statement*
# [009] regio_decl
regio_decl ::= 'module' IDENTIFIER
# [010] statement
statement ::= annotation* statement_core | kernel_decl | ad_handler_decl | nondum_functio_decl
# [011] ad_handler_decl
ad_handler_decl ::= annotation* ad_annotation annotation* functio_decl
# [012] nondum_functio_decl
nondum_functio_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [013] statement_core
statement_core ::= importa_decl | binding_decl | functio_decl | genus_decl | implendum_decl | typus_decl | ordo_decl | discretio_decl | schema_decl | si_stmt | dum_stmt | itera_stmt | elige_stmt | discerne_stmt | custodi_stmt | fac_stmt | redde_stmt | tacebit_stmt | cede_stmt | rumpe_stmt | perge_stmt | tacet_stmt | siste_stmt | iace_stmt | adfirma_stmt | requirit_stmt | reice_stmt | nota_stmt | incipit_stmt | ex_stmt | probandum_decl | proba_stmt | block_stmt | inc_dec_stmt | expr_stmt
# [014] binding_decl
binding_decl ::= fixum_decl | varia_decl | sit_decl | ref_decl | array_destruct | object_destruct
# [015] expr_stmt
expr_stmt ::= expression
# [016] block_stmt
block_stmt ::= '{' statement* '}'
# [017] const_init
const_init ::= insere_expr | expression
# [018] insere_expr
insere_expr ::= 'embed' STRING
# [019] name_slot
name_slot ::= IDENTIFIER | '?'
# [020] fixum_decl
fixum_decl ::= ('const' 'size' IDENTIFIER '=' NATURAL) | ('const' type_annotation IDENTIFIER '=' const_init)
# [021] varia_decl
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' value_marker? expression) | (('↤' | '↞') assignment via_clause? inline_default?) | ('↢' expression))?
# [022] sit_decl
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' value_marker? expression) | (('↤' | '↞') assignment via_clause? inline_default?) | ('↢' expression))?)
# [023] ref_decl
ref_decl ::= 'ref' concrete_type IDENTIFIER '←' expression
# [024] array_destruct
array_destruct ::= ('let' | 'mut') array_pattern '←' expression
# [025] object_destruct
object_destruct ::= ('let' | 'mut') object_pattern '←' expression
# [026] functio_decl
functio_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? block_stmt
# [027] kernel_decl
kernel_decl ::= annotation* 'kernel' IDENTIFIER generic_params? '(' param_list ')' func_modifier* kernel_mode? return_clause? alternate_exit_clause? block_stmt
# [028] kernel_mode
kernel_mode ::= 'relaxed' | 'unsafe'
# [029] param_list
param_list ::= (parameter (',' parameter)*)?
# [030] generic_params
generic_params ::= '<' (type_param_list (',' size_param_list)? (',' policy_param_list)? | size_param_list (',' policy_param_list)? | policy_param_list) '>'
# [031] type_param_list
type_param_list ::= generic_param (',' generic_param)*
# [032] size_param_list
size_param_list ::= size_param (',' size_param)*
# [033] policy_param_list
policy_param_list ::= policy_param (',' policy_param)*
# [034] generic_param
generic_param ::= float_param | signed_param | unsigned_param | bits_param | word_param | page_param | IDENTIFIER generic_bound? generic_type_default?
# [035] float_param
float_param ::= 'float' IDENTIFIER generic_type_default?
# [036] signed_param
signed_param ::= 'signed' IDENTIFIER generic_type_default?
# [037] unsigned_param
unsigned_param ::= 'unsigned' IDENTIFIER generic_type_default?
# [038] bits_param
bits_param ::= 'bits' IDENTIFIER generic_type_default?
# [039] word_param
word_param ::= 'word' IDENTIFIER generic_type_default?
# [040] page_param
page_param ::= 'page' IDENTIFIER generic_type_default?
# [041] size_param
size_param ::= 'size' IDENTIFIER generic_size_default?
# [042] policy_param
policy_param ::= 'via' IDENTIFIER generic_policy_domain? generic_policy_default?
# [043] generic_policy_domain
generic_policy_domain ::= '∈' (IDENTIFIER | '[' IDENTIFIER (',' IDENTIFIER)* ']')
# [044] generic_policy_default
generic_policy_default ::= '=' IDENTIFIER
# [045] generic_bound
generic_bound ::= 'implements' contract_ref ('∩' contract_ref)*
# [046] contract_ref
contract_ref ::= IDENTIFIER ('<' type_annotation (',' type_annotation)* '>')?
# [047] generic_type_default
generic_type_default ::= '=' type_annotation
# [048] generic_size_default
generic_size_default ::= '=' NATURAL
# [049] call_type_args
call_type_args ::= '<' call_type_arg (',' call_type_arg)* '>'
# [050] call_type_arg
call_type_arg ::= policy_arg | type_annotation | call_size_arg
# [051] policy_arg
policy_arg ::= 'via' IDENTIFIER
# [052] call_size_arg
call_size_arg ::= NATURAL dimension_tail? | IDENTIFIER dimension_tail | spelled_lift | '[' figura_list? ']'
# [053] dimension_tail
dimension_tail ::= ('/' NATURAL)+ (('+' | '-') NATURAL)* | (('+' | '-') NATURAL)+
# [054] parameter
parameter ::= 'rest'? 'axis'? type_annotation name_slot 'optional'? ('as' IDENTIFIER)? ('coalesce' expression)?
# [055] func_modifier
func_modifier ::= 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'readonly' | 'throws' | 'free' | 'options' IDENTIFIER | 'pure'
# [056] callable_purity
callable_purity ::= ('readonly' | 'free' | 'pure')+
# [057] callable_posture
callable_posture ::= ('async' 'generator'?) | 'generator'
# [058] return_clause
return_clause ::= '→' type_annotation
# [059] alternate_exit_clause
alternate_exit_clause ::= '⇥' type_annotation
# [060] ergo_joint
ergo_joint ::= 'then'
# [061] clausura_joint
clausura_joint ::= '∴'
# [062] clausura_expr
clausura_expr ::= compact_clausura_expr | clausura_legacy_expr
# [063] compact_clausura_expr
compact_clausura_expr ::= clausura_signature clausura_joint (expression | fac_block)
# [064] clausura_signature
clausura_signature ::= (clausura_param | '(' clausura_params? ')') callable_purity? return_clause? alternate_exit_clause?
# [065] fac_block
fac_block ::= 'do' fac_modifier? block_stmt cape_clause?
# [066] clausura_legacy_expr
clausura_legacy_expr ::= 'lambda' clausura_params? callable_purity? ('→' type_annotation)? (':' expression | block_stmt)
# [067] clausura_params
clausura_params ::= clausura_param (',' clausura_param)*
# [068] clausura_param
clausura_param ::= type_annotation name_slot
# [069] genus_decl
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
# [070] genus_member
genus_member ::= annotation* (genus_field_decl | functio_method_decl) | kernel_decl | nondum_method_decl
# [071] nondum_method_decl
nondum_method_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [072] genus_field_decl
genus_field_decl ::= (('let' | 'mut') type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
# [073] genus_const_decl
genus_const_decl ::= 'const' type_annotation IDENTIFIER '=' const_init
# [074] field_decl
field_decl ::= (('let' | 'mut')? type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
# [075] functio_method_decl
functio_method_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? block_stmt
# [076] annotation
annotation ::= nucleum_annotation | radix_annotation | braced_annotation | annotation_sugar
# [077] annotation_name
annotation_name ::= ANNOTATION_NAME | 'fragment'
# [078] braced_annotation
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
# [079] annotation_field_list
annotation_field_list ::= annotation_field (',' annotation_field)*
# [080] annotation_field
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
# [081] annotation_sugar
annotation_sugar ::= '@' annotation_name NON_NEWLINE_TOKEN* NEWLINE
# [082] nucleum_annotation
nucleum_annotation ::= nucleum_sugar | nucleum_braced
# [083] nucleum_sugar
nucleum_sugar ::= '@' 'kernel' nucleum_modifier? NEWLINE
# [084] nucleum_braced
nucleum_braced ::= '@' 'kernel' '{' '}'
# [085] nucleum_modifier
nucleum_modifier ::= nucleum_tier
# [086] nucleum_tier
nucleum_tier ::= 'relaxed' | 'unsafe'
# [087] radix_annotation
radix_annotation ::= '@' 'radix' radix_directive NEWLINE
# [088] radix_directive
radix_directive ::= 'lane' STRING | 'backward' STRING | 'contract' STRING | 'type' IDENTIFIER 'mut' concrete_type+
# [089] ad_annotation
ad_annotation ::= '@' 'answer' ASCII_STRING NEWLINE
# [090] nondum_annotation
nondum_annotation ::= '@' 'unstable' NON_NEWLINE_TOKEN* NEWLINE | '@' 'unstable' '{' annotation_field_list? '}'
# [091] implendum_decl
implendum_decl ::= 'interface' IDENTIFIER generic_params? '{' implendum_method_decl* '}'
# [092] implendum_method_decl
implendum_method_decl ::= annotation* 'fn' IDENTIFIER '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [093] typus_decl
typus_decl ::= 'type' IDENTIFIER generic_params? '=' type_annotation
# [094] ordo_decl
ordo_decl ::= 'enum' IDENTIFIER '{' enum_member (',' enum_member)* '}'
# [095] enum_member
enum_member ::= IDENTIFIER ('=' ('-'? NUMBER | STRING))?
# [096] discretio_decl
discretio_decl ::= 'union' IDENTIFIER generic_params? '{' union_fields? variant (',' variant)* '}'
# [097] union_fields
union_fields ::= annotation+ field_decl union_member*
# [098] union_member
union_member ::= annotation* field_decl
# [099] variant
variant ::= IDENTIFIER ('{' variant_fields '}')?
# [100] variant_fields
variant_fields ::= (type_annotation IDENTIFIER)*
# [101] schema_decl
schema_decl ::= 'schema' IDENTIFIER '{' (schema_column (NEWLINE schema_column)*)? '}'
# [102] schema_column
schema_column ::= 'column' type_annotation IDENTIFIER (':' IDENTIFIER)?
# [103] importa_decl
importa_decl ::= importa_record | importa_sugar
# [104] importa_record
importa_record ::= 'import' '{' import_field_list '}'
# [105] import_field_list
import_field_list ::= import_field (',' import_field)*
# [106] import_field
import_field ::= ex_field | visibilitas_field | nomen_field | ut_field | omnia_field
# [107] ex_field
ex_field ::= 'from' '=' STRING
# [108] visibilitas_field
visibilitas_field ::= 'visibility' '=' publica
# [109] nomen_field
nomen_field ::= 'name' '=' IDENTIFIER
# [110] ut_field
ut_field ::= 'as' '=' IDENTIFIER
# [111] omnia_field
omnia_field ::= 'all' '=' IDENTIFIER
# [112] importa_sugar
importa_sugar ::= 'import' 'from' STRING publica? (named_import | wildcard_import | selective_import)? | 'import' import_target STRING publica? (named_import | wildcard_import | selective_import)?
# [113] import_target
import_target ::= IDENTIFIER
# [114] publica
publica ::= 'public'
# [115] named_import
named_import ::= 'let' IDENTIFIER | IDENTIFIER ('as' IDENTIFIER)?
# [116] wildcard_import
wildcard_import ::= '*' 'as' IDENTIFIER
# [117] selective_import
selective_import ::= 'let' object_pattern | 'const' import_value_binding (',' import_value_binding)*
# [118] import_value_binding
import_value_binding ::= IDENTIFIER ('as' IDENTIFIER)?
# [119] type_annotation
type_annotation ::= union_hole_type | concrete_type
# [120] concrete_type
concrete_type ::= intersection_type ('∪' intersection_type)*
# [121] union_hole_type
union_hole_type ::= ('ref' | 'mut' | 'own' | 'copy')? '∪'
# [122] intersection_type
intersection_type ::= owned_type ('∩' owned_type)*
# [123] owned_type
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
# [124] base_type
base_type ::= hole_type | function_type | param_int_type | param_float_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
# [125] param_int_type
param_int_type ::= ('signed' | 'unsigned') '[' figura ']'
# [126] param_float_type
param_float_type ::= 'float' '[' figura ',' figura (',' figura)? ']'
# [127] failable_promissum_type
failable_promissum_type ::= IDENTIFIER '<' type_annotation alternate_exit_clause '>'
# [128] ratio_type
ratio_type ::= 'record' '<' ('*' | labeled_type_argument (',' labeled_type_argument)*) '>'
# [129] hole_type
hole_type ::= '_'
# [130] qualified_type
qualified_type ::= type_head ('.' IDENTIFIER)*
# [131] type_head
type_head ::= IDENTIFIER | 'wrapping'
# [132] type_arguments
type_arguments ::= '<' type_argument (',' type_argument)* '>'
# [133] type_argument
type_argument ::= labeled_type_argument | policy_arg | range_argument | sized_range_argument | spelled_lift | type_annotation | NATURAL | shape_suffix
# [134] labeled_type_argument
labeled_type_argument ::= IDENTIFIER ':' type_annotation
# [135] range_argument
range_argument ::= range_bound range_glyph range_bound
# [136] sized_range_argument
sized_range_argument ::= 'size' range_argument
# [137] range_glyph
range_glyph ::= '‥' | '…'
# [138] range_bound
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
# [139] width_type_sugar
width_type_sugar ::= WIDTH_MARKER | WORDS_SUGAR | PAGES_SUGAR | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
# [140] shape_suffix
shape_suffix ::= '[' figura_list? ']'
# [141] figura
figura ::= spelled_lift | figura_product (('+' | '-') NATURAL)*
# [142] spelled_lift
spelled_lift ::= 'size' lift_extent
# [143] lift_extent
lift_extent ::= '_' | NATURAL | '-' NATURAL | '(' figura ')' | IDENTIFIER | '[' figura_list? ']'
# [144] figura_product
figura_product ::= figura_primary ('/' NATURAL)*
# [145] figura_primary
figura_primary ::= '_' | NATURAL | IDENTIFIER | '[' figura_list? ']' | '(' figura ')'
# [146] figura_list
figura_list ::= figura (',' (figura | range_argument))*
# [147] function_type
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
# [148] type_list
type_list ::= type_annotation (',' type_annotation)*
# [149] si_stmt
si_stmt ::= 'if' si_tail
# [150] si_tail
si_tail ::= expression arm ('elif' si_tail | secus_clause)?
# [151] secus_clause
secus_clause ::= 'else' else_arm
# [152] arm
arm ::= (block_stmt | ergo_joint statement) cape_clause?
# [153] else_arm
else_arm ::= (block_stmt | ergo_joint statement) cape_clause?
# [154] dum_stmt
dum_stmt ::= 'while' expression (block_stmt | ergo_joint statement) cape_clause?
# [155] itera_stmt
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? ('if' expression)* (block_stmt | ergo_joint statement) cape_clause?
# [156] itera_clause
itera_clause ::= ('from' | 'range') expression ('with' expression)* | implied_range ('with' (implied_range | expression))* | unbounded_range
# [157] implied_range
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
# [158] unbounded_range
unbounded_range ::= '∞' ('step' additive_expr)?
# [159] itera_binding
itera_binding ::= array_pattern | object_pattern | name_slot conversio_expr? (('with' name_slot conversio_expr?) | (',' name_slot conversio_expr?))*
# [160] apud_clause
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
# [161] elige_stmt
elige_stmt ::= 'switch' expression '{' casu_elige_clause* ceterum_clause? '}' cape_clause?
# [162] casu_elige_clause
casu_elige_clause ::= 'case' expression (block_stmt | ergo_joint statement)
# [163] ceterum_clause
ceterum_clause ::= 'default' (block_stmt | ergo_joint statement)
# [164] discerne_stmt
discerne_stmt ::= 'match' 'all'? discriminants '{' casu_variant_clause* ceterum_clause? '}'
# [165] discriminants
discriminants ::= subject_path ('with' subject_path)*
# [166] subject_path
subject_path ::= IDENTIFIER ('.' IDENTIFIER)*
# [167] casu_variant_clause
casu_variant_clause ::= 'case' patterns (block_stmt | ergo_joint statement)
# [168] patterns
patterns ::= pattern ('with' pattern)*
# [169] pattern
pattern ::= pattern_atom ('or' pattern_atom)*
# [170] pattern_atom
pattern_atom ::= '_' | negated_number | literal | type_pattern | (IDENTIFIER ut_pattern?)
# [171] negated_number
negated_number ::= '-' NUMBER
# [172] type_pattern
type_pattern ::= IDENTIFIER type_arguments? ut_pattern?
# [173] ut_pattern
ut_pattern ::= ('as' IDENTIFIER) | (('let' | 'mut') pattern_binding (',' pattern_binding)*)
# [174] pattern_binding
pattern_binding ::= (IDENTIFIER ('as' IDENTIFIER)?) | '?'
# [175] custodi_stmt
custodi_stmt ::= 'guard' '{' si_guard_clause+ '}'
# [176] si_guard_clause
si_guard_clause ::= 'if' expression (block_stmt | ergo_joint statement)
# [177] ex_stmt
ex_stmt ::= 'from' expression ('let' | 'mut') extract_fields
# [178] extract_fields
extract_fields ::= extract_field (',' extract_field)* (',' ceteri_field)? | ceteri_field
# [179] extract_field
extract_field ::= IDENTIFIER ('as' IDENTIFIER)?
# [180] ceteri_field
ceteri_field ::= 'rest' IDENTIFIER
# [181] redde_stmt
redde_stmt ::= 'return' ('thread' expression? | 'await' expression | expression?)
# [182] tacebit_stmt
tacebit_stmt ::= 'await' expression
# [183] cede_stmt
cede_stmt ::= 'yield' expression
# [184] rumpe_stmt
rumpe_stmt ::= 'break'
# [185] perge_stmt
perge_stmt ::= 'continue'
# [186] tacet_stmt
tacet_stmt ::= 'pass'
# [187] siste_stmt
siste_stmt ::= 'stop'
# [188] iace_stmt
iace_stmt ::= iace_expr | iace_guarded_expr
# [189] iace_expr
iace_expr ::= ('throw' | 'panic') expression
# [190] iace_guarded_expr
iace_guarded_expr ::= ('throw' | 'panic') expression NO_NEWLINE 'if' expression
# [191] cape_clause
cape_clause ::= 'catch' IDENTIFIER block_stmt
# [192] adfirma_stmt
adfirma_stmt ::= 'assert' expression ('panic' expression)?
# [193] requirit_stmt
requirit_stmt ::= 'require' expression 'throw' expression
# [194] reice_stmt
reice_stmt ::= 'reject' expression 'throw' expression
# [195] expression
expression ::= assignment
# [196] transfer
transfer ::= ternary ('⇇' ternary)?
# [197] value_marker
value_marker ::= 'own' | 'copy'
# [198] assignment
assignment ::= transfer ('←' 'copy'? assignment | ('↤' | '↞') assignment via_clause? inline_default?)?
# [199] inc_dec_stmt
inc_dec_stmt ::= place ('↑' | '↓')
# [200] place
place ::= call_expr
# [201] ternary
ternary ::= aut_expr ('✓' expression '✗' aut_expr)?
# [202] aut_expr
aut_expr ::= et_expr (('or') et_expr)*
# [203] et_expr
et_expr ::= equality (('and') equality)*
# [204] equality
equality ::= comparison equality_tail*
# [205] equality_tail
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('is' | 'not' 'is') type_annotation
# [206] comparison
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉') format_expr)*
# [207] format_expr
format_expr ::= bitwise_or_expr ('¶' STRING)?
# [208] bitwise_or_expr
bitwise_or_expr ::= bitwise_xor_expr ('∨' bitwise_xor_expr)*
# [209] bitwise_xor_expr
bitwise_xor_expr ::= bitwise_and_expr ('⊻' bitwise_and_expr)*
# [210] bitwise_and_expr
bitwise_and_expr ::= shift_expr ('∧' shift_expr)*
# [211] shift_expr
shift_expr ::= range_expr (('⇐' | '⇒') range_expr)*
# [212] range_expr
range_expr ::= additive_expr range_tail?
# [213] range_tail
range_tail ::= ('‥' | '…' | 'exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
# [214] additive_expr
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
# [215] multiplicative_expr
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
# [216] vel_expr
vel_expr ::= unary_expr ('coalesce' 'each'? vel_rhs)*
# [217] vel_rhs
vel_rhs ::= unary_expr vel_range_tail?
# [218] vel_range_tail
vel_range_tail ::= ('‥' | '…' | 'exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
# [219] unary_expr
unary_expr ::= ('-' | '¬' | 'not' | '√' | '∛' | '∜' | MATH_WORD) unary_expr | rounding_expr | finge_expr | cast_expr
# [220] rounding_expr
rounding_expr ::= '⌊' expression ('⌋' | '⌉') | '⌈' expression '⌉'
# [221] gradient_expr
gradient_expr ::= call_expr ('∇' gradient_selection?)?
# [222] gradient_selection
gradient_selection ::= '[' gradient_place (',' gradient_place)* ']'
# [223] gradient_place
gradient_place ::= expression
# [224] cast_expr
cast_expr ::= gradient_expr ('∷' type_annotation | conversio_expr | '↠' type_annotation via_clause? inline_default?)* inline_default?
# [225] conversio_expr
conversio_expr ::= conversio_tail
# [226] conversio_tail
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
# [227] via_clause
via_clause ::= 'via' IDENTIFIER
# [228] inline_default
inline_default ::= '⊥' unary_expr
# [229] call_expr
call_expr ::= primary (call_suffix | member_suffix | transpose_suffix | optional_suffix | non_null_suffix)*
# [230] call_suffix
call_suffix ::= call_type_args? '(' argument_list ')'
# [231] member_suffix
member_suffix ::= '.' IDENTIFIER | '[' expression ']'
# [232] transpose_suffix
transpose_suffix ::= '⊺'
# [233] optional_suffix
optional_suffix ::= '?.' IDENTIFIER | '?[' expression ']' | '?(' argument_list ')'
# [234] non_null_suffix
non_null_suffix ::= '!.' IDENTIFIER | '![' expression ']' | '!(' argument_list ')'
# [235] argument_list
argument_list ::= (argument (',' argument)*)?
# [236] argument
argument ::= template_argument | (call_marker | 'axis')? 'spread'? expression
# [237] call_marker
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
# [238] template_argument
template_argument ::= 'spread'? IDENTIFIER ':' expression
# [239] literal
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'nan' | 'π'
# [240] regex_literal
regex_literal ::= REGEX_TYPE_WORD REGEX_BODY | '_' REGEX_BODY
# [241] primary
primary ::= IDENTIFIER | literal | regex_literal | 'self' | array_literal | json_literal | typed_constructor | iuncta_expr | ad_expr | clausura_expr | praefixum_expr | scriptum_expr | lege_expr | reducta_expr | carried_reducta_expr | scan_expr | sort_expr | capta_expr | '(' expression ')'
# [242] ad_expr
ad_expr ::= 'call' ASCII_STRING ad_opener?
# [243] ad_opener
ad_opener ::= '(' expression ')'
# [244] array_literal
array_literal ::= '[' array_element_list? ']'
# [245] array_element_list
array_element_list ::= array_element (',' array_element)*
# [246] array_element
array_element ::= argument | '_'
# [247] iuncta_expr
iuncta_expr ::= 'tuple' type_arguments '[' argument_list? ']'
# [248] json_literal
json_literal ::= '{' (json_member (',' json_member)*)? '}'
# [249] json_member
json_member ::= STRING ':' json_value
# [250] typed_constructor
typed_constructor ::= type_annotation '{' field_list? '}' construction_source? | hole_type '{' field_list? '}' construction_source? | type_annotation json_literal | hole_type json_literal | '{' field_list '}' construction_source? | type_annotation '[' array_element_list? ']'
# [251] field_list
field_list ::= field_init (',' field_init)*
# [252] field_init
field_init ::= (field_key '=' expression) | IDENTIFIER
# [253] field_key
field_key ::= IDENTIFIER | STRING | '[' expression ']'
# [254] construction_source
construction_source ::= 'from' call_expr
# [255] json_value
json_value ::= json_object | json_array | json_string | json_number | 'true' | 'false' | 'null'
# [256] json_object
json_object ::= '{' (json_member (',' json_member)*)? '}'
# [257] json_array
json_array ::= '[' (json_value (',' json_value)*)? ']'
# [258] json_string
json_string ::= STRING
# [259] json_number
json_number ::= NUMBER
# [260] finge_expr
finge_expr ::= 'variant' qualified_ident ('{' field_list? '}')? ('∷' type_annotation)?
# [261] qualified_ident
qualified_ident ::= IDENTIFIER ('.' IDENTIFIER)*
# [262] praefixum_expr
praefixum_expr ::= 'comptime' block_stmt
# [263] scriptum_expr
scriptum_expr ::= 'format' '(' STRING (',' expression)* ')'
# [264] lege_expr
lege_expr ::= 'read' 'line'?
# [265] reducta_head
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
# [266] reducta_expr
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight) ('and' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
# [267] reducta_op
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first'
# [268] reducta_source
reducta_source ::= vel_rhs | implied_range_tight
# [269] implied_range_tight
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
# [270] reducta_group
reducta_group ::= 'per' (group_key | '[' expression (',' expression)* ']')
# [271] group_key
group_key ::= unary_expr
# [272] reducta_body
reducta_body ::= ('let' | 'mut') IDENTIFIER conversio_expr? ('and' IDENTIFIER conversio_expr?)* ('if' expression)* (block_stmt | '∴' expression)
# [273] carried_reducta_expr
carried_reducta_expr ::= 'reduce' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? 'carry' expression 'as' IDENTIFIER (('mut' | 'let') itera_binding)? ('if' expression)* (block_stmt | '∴' expression)
# [274] scan_expr
scan_expr ::= 'scan' 'via' scan_op ('total' ('inclusive' | 'exclusive'))? 'from' expression apud_clause scan_group? scan_order_clause? filum_clause 'let' IDENTIFIER conversio_tail? block_stmt
# [275] scan_op
scan_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'first' | 'all' | 'any' | 'count'
# [276] scan_group
scan_group ::= 'per' expression
# [277] scan_order_clause
scan_order_clause ::= 'order' ('asc' | 'desc')
# [278] sort_expr
sort_expr ::= 'sort' 'via' sort_direction ('from' | 'ref') expression sort_body?
# [279] sort_direction
sort_direction ::= 'asc' | 'desc'
# [280] sort_body
sort_body ::= ('let' | 'mut') IDENTIFIER block_stmt
# [281] filum_clause
filum_clause ::= 'thread' 'lane'
# [282] capta_expr
capta_expr ::= 'trap' block_stmt
# [283] object_pattern
object_pattern ::= '{' pattern_property (',' pattern_property)* '}'
# [284] pattern_property
pattern_property ::= 'rest'? IDENTIFIER ('as' IDENTIFIER)?
# [285] array_pattern
array_pattern ::= '[' array_pattern_element (',' array_pattern_element)* ']'
# [286] array_pattern_element
array_pattern_element ::= '?' | 'rest'? name_slot
# [287] nota_stmt
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
# [288] entry_header
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
# [289] incipit_stmt
incipit_stmt ::= 'main' entry_header block_stmt
# [290] probandum_decl
probandum_decl ::= 'describe' STRING proba_modifier* '{' probandum_body '}'
# [291] probandum_body
probandum_body ::= (praepara_block | probandum_decl | proba_stmt)*
# [292] proba_stmt
proba_stmt ::= 'test' STRING proba_modifier* block_stmt
# [293] proba_modifier
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
# [294] praepara_block
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
# [295] fac_stmt
fac_stmt ::= 'do' fac_modifier? block_stmt cape_clause? ('while' expression)?
# [296] fac_modifier
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible'
# [297] IDENTIFIER
IDENTIFIER ::=
# [298] MATH_WORD
MATH_WORD ::=
# [299] NUMBER
NUMBER ::=
# [300] NATURAL
NATURAL ::=
# [301] STRING
STRING ::=
# [302] ASCII_STRING
ASCII_STRING ::=
# [303] BACKTICK_STRING
BACKTICK_STRING ::=
# [304] OCTETI_STRING
OCTETI_STRING ::=
# [305] REGEX_TYPE_WORD
REGEX_TYPE_WORD ::=
# [306] REGEX_BODY
REGEX_BODY ::=
# [307] NEWLINE
NEWLINE ::=
# [308] WIDTH_MARKER
WIDTH_MARKER ::=
# [309] WORDS_SUGAR
WORDS_SUGAR ::=
# [310] PAGES_SUGAR
PAGES_SUGAR ::=
# [311] COMPLEX_WIDTH_SUGAR
COMPLEX_WIDTH_SUGAR ::=
# [312] LISTA_WIDTH_SUGAR
LISTA_WIDTH_SUGAR ::=
# [313] TENSOR_WIDTH_SUGAR
TENSOR_WIDTH_SUGAR ::=
# [314] SPARSA_WIDTH_SUGAR
SPARSA_WIDTH_SUGAR ::=
# [315] VECTOR_WIDTH_SUGAR
VECTOR_WIDTH_SUGAR ::=
# [316] MATRIX_WIDTH_SUGAR
MATRIX_WIDTH_SUGAR ::=
# [317] FRONTMATTER_DELIMITER
FRONTMATTER_DELIMITER ::=
# [318] TOML_LINES
TOML_LINES ::=
# [319] TOML_MARKER
TOML_MARKER ::=
# [320] FABER_MARKER
FABER_MARKER ::=
# [321] FABER_TEST_MARKER
FABER_TEST_MARKER ::=
# [322] STREAM_MARKER
STREAM_MARKER ::=
# [323] STREAM_LINES
STREAM_LINES ::=
# [324] ANNOTATION_NAME
ANNOTATION_NAME ::=
# [325] ANNOTATION_FIELD_NAME
ANNOTATION_FIELD_NAME ::=
# [326] NON_NEWLINE_TOKEN
NON_NEWLINE_TOKEN ::=
# [327] NO_NEWLINE
NO_NEWLINE ::=
```

Fetch list: https://faberlang.dev/agents/index.md
