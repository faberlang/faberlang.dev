# Grammar productions

Every Faber grammar rule, in EBNF, with the words in quotes shown in the
English reader spellings. Rule names and UPPERCASE lexical terminals are the
stable Latin identities. The compiler's own grammar is the authority; this page
is generated from it. Grammar examples are fragments, not standalone programs.
For the short forms the other pages use, read
https://faberlang.org/agents/grammar.md. The human language overview is
https://faberlang.org/language/.

```ebnf
# [001] fab_file
fab_file ::= frontmatter program file_section* | toml_section? file_section* faber_section file_section* | program file_section* | faber_test_section file_section* | toml_section? file_section* faber_section file_section* faber_test_section file_section* | toml_section? file_section* faber_test_section file_section* faber_section file_section* | frontmatter faber_test_section file_section* | program file_section* faber_test_section file_section* | faber_test_section file_section* faber_section file_section* | toml_section? file_section* sexp_ir_section file_section*
# [002] frontmatter
frontmatter ::= FRONTMATTER_DELIMITER NEWLINE TOML_LINES FRONTMATTER_DELIMITER NEWLINE?
# [003] toml_section
toml_section ::= TOML_MARKER NEWLINE TOML_LINES
# [004] faber_section
faber_section ::= FABER_MARKER NEWLINE program
# [005] faber_test_section
faber_test_section ::= FABER_TEST_MARKER NEWLINE statement*
# [006] file_section
file_section ::= stream_section | sexp_ir_section | latex_explain_section | lean_section | license_section
# [007] stream_section
stream_section ::= STREAM_MARKER NEWLINE STREAM_LINES
# [008] program
program ::= regio_decl? statement*
# [009] regio_decl
regio_decl ::= annotation* 'module' IDENTIFIER
# [010] statement
statement ::= annotation* statement_core | kernel_decl | answer_decl | ad_handler_decl | nondum_functio_decl
# [011] answer_decl
answer_decl ::= annotation* 'answer' ASCII_STRING '(' param_list ')' func_modifier* (callable_posture? return_clause? alternate_exit_clause? statement_body | 'external' callable_posture? return_clause? alternate_exit_clause?)
# [012] ad_handler_decl
ad_handler_decl ::= annotation* ad_annotation annotation* functio_decl
# [013] nondum_functio_decl
nondum_functio_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [014] statement_core
statement_core ::= importa_decl | binding_decl | functio_decl | genus_decl | implendum_decl | typus_decl | ordo_decl | discretio_decl | schema_decl | spatium_decl | si_stmt | itera_stmt | elige_stmt | discerne_stmt | custodi_stmt | fac_stmt | redde_stmt | exspecta_stmt | cede_stmt | rumpe_stmt | perge_stmt | tacet_stmt | siste_stmt | iace_stmt | adfirma_stmt | requirit_stmt | reice_stmt | nota_stmt | incipit_stmt | ex_stmt | probandum_decl | proba_stmt | block_stmt | inc_dec_stmt | expr_stmt
# [015] binding_decl
binding_decl ::= fixum_decl | varia_decl | sit_decl | ref_decl | array_destruct | object_destruct
# [016] expr_stmt
expr_stmt ::= expression
# [017] block_stmt
block_stmt ::= '{' statement* '}'
# [018] const_init
const_init ::= insere_expr | expression
# [019] insere_expr
insere_expr ::= 'embed' STRING
# [020] name_slot
name_slot ::= IDENTIFIER | '?'
# [021] fixum_decl
fixum_decl ::= ('const' 'size' IDENTIFIER '=' NATURAL) | ('const' type_annotation IDENTIFIER '=' const_init)
# [022] varia_decl
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?
# [023] sit_decl
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?)
# [024] ref_decl
ref_decl ::= 'ref' concrete_type IDENTIFIER '←' expression
# [025] array_destruct
array_destruct ::= ('let' | 'mut') array_pattern ('←' (expression | await_rhs))
# [026] object_destruct
object_destruct ::= ('let' | 'mut') object_pattern ('←' (expression | await_rhs))
# [027] functio_decl
functio_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
# [028] kernel_decl
kernel_decl ::= annotation* 'kernel' IDENTIFIER generic_params? '(' param_list ')' func_modifier* kernel_mode? return_clause? alternate_exit_clause? statement_body
# [029] kernel_mode
kernel_mode ::= 'relaxed' | 'unsafe'
# [030] param_list
param_list ::= (parameter (',' parameter)*)?
# [031] generic_params
generic_params ::= '<' (type_param_list (',' size_param_list)? (',' policy_param_list)? | size_param_list (',' policy_param_list)? | policy_param_list) '>'
# [032] type_param_list
type_param_list ::= generic_param (',' generic_param)*
# [033] size_param_list
size_param_list ::= size_param (',' size_param)*
# [034] policy_param_list
policy_param_list ::= policy_param (',' policy_param)*
# [035] generic_param
generic_param ::= float_param | decimal_param | signed_param | unsigned_param | bits_param | word_param | page_param | IDENTIFIER generic_bound? generic_type_default?
# [036] float_param
float_param ::= 'float' IDENTIFIER generic_type_default?
# [037] decimal_param
decimal_param ::= 'decimal' IDENTIFIER generic_type_default?
# [038] signed_param
signed_param ::= 'signed' IDENTIFIER generic_type_default?
# [039] unsigned_param
unsigned_param ::= 'unsigned' IDENTIFIER generic_type_default?
# [040] bits_param
bits_param ::= 'bits' IDENTIFIER generic_type_default?
# [041] word_param
word_param ::= 'word' IDENTIFIER generic_type_default?
# [042] page_param
page_param ::= 'page' IDENTIFIER generic_type_default?
# [043] size_param
size_param ::= 'size' IDENTIFIER generic_size_default?
# [044] policy_param
policy_param ::= 'via' IDENTIFIER generic_policy_domain? generic_policy_default?
# [045] generic_policy_domain
generic_policy_domain ::= '∈' (IDENTIFIER | '[' IDENTIFIER (',' IDENTIFIER)* ']')
# [046] generic_policy_default
generic_policy_default ::= '=' IDENTIFIER
# [047] generic_bound
generic_bound ::= 'implements' contract_ref ('∩' contract_ref)*
# [048] contract_ref
contract_ref ::= IDENTIFIER ('<' type_annotation (',' type_annotation)* '>')?
# [049] generic_type_default
generic_type_default ::= '=' type_annotation
# [050] generic_size_default
generic_size_default ::= '=' NATURAL
# [051] call_type_args
call_type_args ::= '<' call_type_arg (',' call_type_arg)* '>'
# [052] call_type_arg
call_type_arg ::= policy_arg | type_annotation | call_size_arg
# [053] policy_arg
policy_arg ::= 'via' (IDENTIFIER | '_')
# [054] call_size_arg
call_size_arg ::= NATURAL dimension_tail? | IDENTIFIER dimension_tail | spelled_lift | '[' figura_list? ']'
# [055] dimension_tail
dimension_tail ::= ('/' NATURAL)+ (('+' | '-') NATURAL)* | (('+' | '-') NATURAL)+
# [056] parameter
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
# [057] func_modifier
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
# [058] callable_purity
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
# [059] callable_posture
callable_posture ::= 'async' | 'generator' | 'stream'
# [060] return_clause
return_clause ::= '→' type_annotation
# [061] alternate_exit_clause
alternate_exit_clause ::= '⇥' type_annotation
# [062] ergo_joint
ergo_joint ::= 'then'
# [063] clausura_expr
clausura_expr ::= 'fn' '(' clausura_params? ')' callable_purity? return_clause? alternate_exit_clause? statement_body
# [064] clausura_params
clausura_params ::= clausura_param (',' clausura_param)*
# [065] clausura_param
clausura_param ::= type_annotation name_slot
# [066] genus_decl
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
# [067] genus_member
genus_member ::= annotation* (genus_field_decl | functio_method_decl) | kernel_decl | nondum_method_decl
# [068] nondum_method_decl
nondum_method_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [069] genus_field_decl
genus_field_decl ::= (('let' | 'mut') type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl | 'const' 'size' IDENTIFIER '=' const_init
# [070] genus_const_decl
genus_const_decl ::= 'const' type_annotation IDENTIFIER '=' const_init
# [071] field_decl
field_decl ::= (('let' | 'mut')? type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
# [072] functio_method_decl
functio_method_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
# [073] annotation
annotation ::= nucleum_annotation | faber_annotation | radix_annotation | braced_annotation | annotation_sugar
# [074] annotation_name
annotation_name ::= ANNOTATION_NAME | 'fragment'
# [075] braced_annotation
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
# [076] annotation_field_list
annotation_field_list ::= annotation_field (',' annotation_field)*
# [077] annotation_field
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
# [078] annotation_sugar
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
# [079] nucleum_annotation
nucleum_annotation ::= nucleum_sugar | nucleum_braced
# [080] nucleum_sugar
nucleum_sugar ::= '@' 'kernel' nucleum_modifier? NEWLINE
# [081] nucleum_braced
nucleum_braced ::= '@' 'kernel' '{' '}'
# [082] nucleum_modifier
nucleum_modifier ::= nucleum_tier
# [083] nucleum_tier
nucleum_tier ::= 'relaxed' | 'unsafe'
# [084] faber_annotation
faber_annotation ::= '@' 'faber' faber_directive NEWLINE?
# [085] faber_directive
faber_directive ::= faber_deprecated_directive | faber_diagnostic_directive | faber_kernel_directive | radix_directive
# [086] faber_deprecated_directive
faber_deprecated_directive ::= 'deprecated' (STRING STRING? | '{' annotation_field_list? '}')?
# [087] faber_diagnostic_directive
faber_diagnostic_directive ::= ('allow' | 'warn' | 'deny') '(' faber_diagnostic_target (',' faber_diagnostic_target)* ')'
# [088] faber_diagnostic_target
faber_diagnostic_target ::= IDENTIFIER ('-' IDENTIFIER)*
# [089] faber_kernel_directive
faber_kernel_directive ::= 'kernel' '{' annotation_field_list? '}'
# [090] radix_annotation
radix_annotation ::= '@' 'radix' radix_directive NEWLINE?
# [091] radix_directive
radix_directive ::= 'lane' STRING | 'backward' STRING | 'contract' STRING | 'type' IDENTIFIER 'mut' concrete_type+
# [092] ad_annotation
ad_annotation ::= '@' 'answer' ASCII_STRING NEWLINE
# [093] nondum_annotation
nondum_annotation ::= '@' 'unstable' (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?) | '@' 'unstable' '{' annotation_field_list? '}'
# [094] implendum_decl
implendum_decl ::= 'interface' IDENTIFIER generic_params? '{' (implendum_size_decl | implendum_method_decl)* '}'
# [095] implendum_size_decl
implendum_size_decl ::= annotation* 'const' 'size' IDENTIFIER
# [096] implendum_method_decl
implendum_method_decl ::= annotation* 'fn' IDENTIFIER '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [097] typus_decl
typus_decl ::= 'type' IDENTIFIER generic_params? '=' type_annotation
# [098] ordo_decl
ordo_decl ::= 'enum' IDENTIFIER '{' enum_member (',' enum_member)* '}'
# [099] enum_member
enum_member ::= annotation* IDENTIFIER ('=' ('-'? NUMBER | STRING))?
# [100] discretio_decl
discretio_decl ::= 'union' IDENTIFIER generic_params? '{' union_fields? variant (',' variant)* '}'
# [101] union_fields
union_fields ::= annotation+ field_decl union_member*
# [102] union_member
union_member ::= annotation* field_decl
# [103] variant
variant ::= annotation* IDENTIFIER ('{' variant_fields '}')?
# [104] variant_fields
variant_fields ::= (type_annotation IDENTIFIER)*
# [105] schema_decl
schema_decl ::= 'schema' IDENTIFIER '{' (schema_column (NEWLINE schema_column)*)? '}'
# [106] schema_column
schema_column ::= 'column' type_annotation IDENTIFIER (':' IDENTIFIER)?
# [107] spatium_decl
spatium_decl ::= 'space' IDENTIFIER generic_params? ('{' space_member* '}' | '=' space_expr)
# [108] space_member
space_member ::= annotation* (space_axis_decl | space_constraint | functio_method_decl)
# [109] space_axis_decl
space_axis_decl ::= 'axis' ('size' | type_annotation) IDENTIFIER '∈' space_axis_domain
# [110] space_axis_domain
space_axis_domain ::= expression
# [111] space_constraint
space_constraint ::= ('with' | 'without') expression
# [112] space_expr
space_expr ::= space_union_expr
# [113] space_union_expr
space_union_expr ::= space_inter_expr (('∪' | '∖') space_inter_expr)*
# [114] space_inter_expr
space_inter_expr ::= space_product_expr ('∩' space_product_expr)*
# [115] space_product_expr
space_product_expr ::= space_postfix_expr ('×' space_postfix_expr)*
# [116] space_postfix_expr
space_postfix_expr ::= space_primary (type_arguments | space_refinement)*
# [117] space_refinement
space_refinement ::= NO_NEWLINE '{' space_constraint+ '}'
# [118] space_primary
space_primary ::= qualified_ident | '(' space_expr ')'
# [119] importa_decl
importa_decl ::= importa_record | importa_sugar
# [120] importa_record
importa_record ::= 'import' '{' import_field_list '}'
# [121] import_field_list
import_field_list ::= import_field (',' import_field)*
# [122] import_field
import_field ::= ex_field | visibilitas_field | nomen_field | ut_field | omnia_field
# [123] ex_field
ex_field ::= 'from' '=' STRING
# [124] visibilitas_field
visibilitas_field ::= 'visibility' '=' publica
# [125] nomen_field
nomen_field ::= 'name' '=' IDENTIFIER
# [126] ut_field
ut_field ::= 'as' '=' IDENTIFIER
# [127] omnia_field
omnia_field ::= 'all' '=' IDENTIFIER
# [128] importa_sugar
importa_sugar ::= 'import' 'from' STRING publica? (named_import | wildcard_import | selective_import)? | 'import' import_target STRING publica? (named_import | wildcard_import | selective_import)?
# [129] import_target
import_target ::= IDENTIFIER
# [130] publica
publica ::= 'public'
# [131] named_import
named_import ::= 'let' IDENTIFIER | IDENTIFIER ('as' IDENTIFIER)?
# [132] wildcard_import
wildcard_import ::= '*' 'as' IDENTIFIER
# [133] selective_import
selective_import ::= 'let' object_pattern | 'const' import_value_binding (',' import_value_binding)*
# [134] import_value_binding
import_value_binding ::= IDENTIFIER ('as' IDENTIFIER)?
# [135] type_annotation
type_annotation ::= union_hole_type | concrete_type
# [136] concrete_type
concrete_type ::= intersection_type ('∪' intersection_type)*
# [137] union_hole_type
union_hole_type ::= ('ref' | 'mut' | 'own' | 'copy')? '∪'
# [138] intersection_type
intersection_type ::= owned_type ('∩' owned_type)*
# [139] owned_type
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
# [140] base_type
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
# [141] punctum_type
punctum_type ::= 'point' '<' space_expr '>'
# [142] param_int_type
param_int_type ::= ('signed' | 'unsigned') '[' figura ']'
# [143] param_float_type
param_float_type ::= 'float' '[' figura ',' figura (',' figura)? ']'
# [144] param_decimal_type
param_decimal_type ::= 'decimal' '[' figura (',' figura)? ']'
# [145] param_bits_type
param_bits_type ::= 'bits' '[' figura ']'
# [146] bounded_text_type
bounded_text_type ::= IDENTIFIER '[' figura ']'
# [147] failable_promissum_type
failable_promissum_type ::= 'async' '<' type_annotation alternate_exit_clause '>'
# [148] ratio_type
ratio_type ::= 'record' '<' ('*' | labeled_type_argument (',' labeled_type_argument)*) '>'
# [149] hole_type
hole_type ::= '_'
# [150] qualified_type
qualified_type ::= type_head ('.' IDENTIFIER)*
# [151] type_head
type_head ::= IDENTIFIER | 'wrapping' | 'async' | 'generator'
# [152] type_arguments
type_arguments ::= '<' type_argument (',' type_argument)* '>'
# [153] type_argument
type_argument ::= labeled_type_argument | policy_arg | range_argument | sized_range_argument | spelled_lift | type_annotation | NATURAL | shape_suffix
# [154] labeled_type_argument
labeled_type_argument ::= IDENTIFIER ':' type_annotation
# [155] range_argument
range_argument ::= range_bound range_glyph range_bound
# [156] sized_range_argument
sized_range_argument ::= 'size' range_argument
# [157] range_glyph
range_glyph ::= '‥' | '…'
# [158] range_bound
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
# [159] width_type_sugar
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
# [160] shape_suffix
shape_suffix ::= '[' figura_list? ']'
# [161] figura
figura ::= spelled_lift | figura_product (('+' | '-') figura_product)*
# [162] spelled_lift
spelled_lift ::= 'size' lift_extent
# [163] lift_extent
lift_extent ::= '_' | NATURAL | '-' NATURAL | '(' figura ')' | size_projection | IDENTIFIER | '[' figura_list? ']'
# [164] figura_product
figura_product ::= figura_primary ('/' NATURAL)*
# [165] figura_primary
figura_primary ::= '_' | NATURAL | size_projection | IDENTIFIER | '[' figura_list? ']' | '(' figura ')'
# [166] size_projection
size_projection ::= IDENTIFIER '.' IDENTIFIER
# [167] figura_list
figura_list ::= (figura | range_argument) (',' (figura | range_argument))*
# [168] function_type
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
# [169] type_list
type_list ::= type_annotation (',' type_annotation)*
# [170] si_stmt
si_stmt ::= 'if' si_tail
# [171] si_tail
si_tail ::= expression arm ('elif' si_tail | secus_clause)?
# [172] secus_clause
secus_clause ::= 'else' else_arm
# [173] statement_body
statement_body ::= block_stmt | ergo_joint statement | '∴' expression
# [174] arm
arm ::= statement_body cape_clause?
# [175] else_arm
else_arm ::= statement_body cape_clause?
# [176] itera_stmt
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? (('while' | 'until') expression)? ('if' expression)? statement_body cape_clause?
# [177] itera_clause
itera_clause ::= ('from' | 'range') expression ('with' (implied_range | reverse_range | expression))* | (implied_range | reverse_range) ('with' (implied_range | reverse_range | expression))* | unbounded_range
# [178] implied_range
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
# [179] reverse_range
reverse_range ::= 'reverse' additive_expr ('‥' | '…' | 'exclusive') additive_expr ('step' additive_expr)?
# [180] unbounded_range
unbounded_range ::= '∞' ('step' additive_expr)?
# [181] itera_binding
itera_binding ::= array_pattern | object_pattern | name_slot conversio_expr? (('with' name_slot conversio_expr?) | (',' name_slot conversio_expr?))*
# [182] apud_clause
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
# [183] elige_stmt
elige_stmt ::= 'switch' expression '{' casu_elige_clause* ceterum_clause? '}' cape_clause?
# [184] casu_elige_clause
casu_elige_clause ::= 'case' expression (',' expression)* statement_body
# [185] ceterum_clause
ceterum_clause ::= 'default' statement_body
# [186] discerne_stmt
discerne_stmt ::= 'match' 'all'? discriminants '{' casu_variant_clause* ceterum_clause? '}'
# [187] discriminants
discriminants ::= subject_path ('with' subject_path)*
# [188] subject_path
subject_path ::= IDENTIFIER ('.' IDENTIFIER)*
# [189] casu_variant_clause
casu_variant_clause ::= 'case' patterns statement_body
# [190] patterns
patterns ::= pattern ('with' pattern)*
# [191] pattern
pattern ::= pattern_atom ('or' pattern_atom)*
# [192] pattern_atom
pattern_atom ::= '_' | negated_number | literal | type_pattern | (IDENTIFIER ut_pattern?)
# [193] negated_number
negated_number ::= '-' NUMBER
# [194] type_pattern
type_pattern ::= IDENTIFIER type_arguments? ut_pattern?
# [195] ut_pattern
ut_pattern ::= ('as' IDENTIFIER) | (('let' | 'mut') pattern_binding (',' pattern_binding)*)
# [196] pattern_binding
pattern_binding ::= (IDENTIFIER ('as' IDENTIFIER)?) | '?'
# [197] custodi_stmt
custodi_stmt ::= 'guard' '{' si_guard_clause+ '}'
# [198] si_guard_clause
si_guard_clause ::= 'if' expression statement_body
# [199] ex_stmt
ex_stmt ::= 'from' expression ('let' | 'mut') extract_fields
# [200] extract_fields
extract_fields ::= extract_field (',' extract_field)* (',' ceteri_field)? | ceteri_field
# [201] extract_field
extract_field ::= IDENTIFIER ('as' IDENTIFIER)?
# [202] ceteri_field
ceteri_field ::= 'rest' IDENTIFIER
# [203] redde_stmt
redde_stmt ::= 'return' ('thread' expression? | 'await' expression | expression?)
# [204] exspecta_stmt
exspecta_stmt ::= 'await' expression
# [205] await_rhs
await_rhs ::= 'await' expression
# [206] cede_stmt
cede_stmt ::= 'yield' ('await' expression | expression)
# [207] rumpe_stmt
rumpe_stmt ::= 'break' (NO_NEWLINE apud_clause)?
# [208] perge_stmt
perge_stmt ::= 'continue' (NO_NEWLINE apud_clause)?
# [209] tacet_stmt
tacet_stmt ::= 'pass'
# [210] siste_stmt
siste_stmt ::= 'stop'
# [211] iace_stmt
iace_stmt ::= iace_expr | iace_guarded_expr
# [212] iace_expr
iace_expr ::= ('throw' | 'panic') expression
# [213] iace_guarded_expr
iace_guarded_expr ::= ('throw' | 'panic') expression NO_NEWLINE 'if' expression
# [214] cape_clause
cape_clause ::= 'catch' IDENTIFIER block_stmt
# [215] adfirma_stmt
adfirma_stmt ::= 'assert' expression ('panic' expression)?
# [216] requirit_stmt
requirit_stmt ::= 'require' expression 'throw' expression
# [217] reice_stmt
reice_stmt ::= 'reject' expression 'throw' expression
# [218] expression
expression ::= assignment
# [219] transfer
transfer ::= ternary ('⇇' ternary)?
# [220] value_marker
value_marker ::= 'own' | 'copy'
# [221] assignment
assignment ::= transfer ('←' ('copy'? assignment | await_rhs) | ('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?)?
# [222] inc_dec_stmt
inc_dec_stmt ::= place ('↑' | '↓')
# [223] place
place ::= call_expr
# [224] ternary
ternary ::= 'when' aut_expr 'then' expression 'else' ternary | aut_expr ('✓' expression '✗' ternary)?
# [225] aut_expr
aut_expr ::= et_expr (('or') et_expr)*
# [226] et_expr
et_expr ::= equality (('and') equality)*
# [227] equality
equality ::= comparison equality_tail*
# [228] equality_tail
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
# [229] comparison
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
# [230] format_expr
format_expr ::= bitwise_or_expr ('¶' STRING)?
# [231] bitwise_or_expr
bitwise_or_expr ::= bitwise_xor_expr ('∨' bitwise_xor_expr)*
# [232] bitwise_xor_expr
bitwise_xor_expr ::= bitwise_and_expr ('⊻' bitwise_and_expr)*
# [233] bitwise_and_expr
bitwise_and_expr ::= shift_expr ('∧' shift_expr)*
# [234] shift_expr
shift_expr ::= range_expr (('⇐' | '⇒') range_expr)*
# [235] range_expr
range_expr ::= additive_expr range_tail?
# [236] range_tail
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
# [237] additive_expr
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
# [238] multiplicative_expr
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
# [239] vel_expr
vel_expr ::= unary_expr (('coalesce' | '⁇') 'each'? vel_rhs)*
# [240] vel_rhs
vel_rhs ::= unary_expr vel_range_tail?
# [241] vel_range_tail
vel_range_tail ::= ('‥' | '…') unary_expr ('step' unary_expr)?
# [242] unary_expr
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
# [243] rounding_expr
rounding_expr ::= '⌊' expression ('⌋' | '⌉') | '⌈' expression '⌉'
# [244] gradient_expr
gradient_expr ::= call_expr ('∇' gradient_selection?)?
# [245] gradient_selection
gradient_selection ::= '[' gradient_place (',' gradient_place)* ']'
# [246] gradient_place
gradient_place ::= expression
# [247] cast_expr
cast_expr ::= gradient_expr ('∷' type_annotation | conversio_expr | '↠' type_annotation via_clause? inline_default?)* inline_default?
# [248] conversio_expr
conversio_expr ::= conversio_tail
# [249] conversio_tail
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
# [250] via_clause
via_clause ::= NO_NEWLINE 'via' NO_NEWLINE IDENTIFIER
# [251] inline_default
inline_default ::= '⊥' unary_expr
# [252] call_expr
call_expr ::= primary (call_suffix | member_suffix | transpose_suffix | imaginary_suffix | optional_suffix | non_null_suffix)*
# [253] call_suffix
call_suffix ::= call_type_args? '(' argument_list ')'
# [254] member_suffix
member_suffix ::= '.' IDENTIFIER | '[' expression ']'
# [255] transpose_suffix
transpose_suffix ::= '⊺'
# [256] imaginary_suffix
imaginary_suffix ::= 'ⅈ'
# [257] optional_suffix
optional_suffix ::= '?' NO_NEWLINE IDENTIFIER | '?[' expression ']' | '?(' argument_list ')'
# [258] non_null_suffix
non_null_suffix ::= '!' NO_NEWLINE IDENTIFIER | '![' expression ']' | '!(' argument_list ')'
# [259] argument_list
argument_list ::= (argument (',' argument)*)?
# [260] argument
argument ::= template_argument | (call_marker | 'axis')? 'spread'? expression
# [261] call_marker
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
# [262] template_argument
template_argument ::= 'spread'? IDENTIFIER ':' expression
# [263] literal
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | 'pass' | '∞' | 'NaN' | 'π'
# [264] regex_literal
regex_literal ::= REGEX_TYPE_WORD NO_NEWLINE REGEX_BODY | '_' NO_NEWLINE REGEX_BODY
# [265] primary
primary ::= 'size' size_projection | IDENTIFIER | literal | regex_literal | 'self' | array_literal | json_literal | typed_constructor | iuncta_expr | ad_expr | aperi_expr | clausura_expr | praefixum_expr | scriptum_expr | lege_expr | reducta_expr | carried_reducta_expr | mapa_expr | scan_expr | sort_expr | capta_expr | '(' expression ')'
# [266] ad_expr
ad_expr ::= 'call' ASCII_STRING ad_opener?
# [267] aperi_expr
aperi_expr ::= 'open' ASCII_STRING ad_opener?
# [268] ad_opener
ad_opener ::= '(' expression ')'
# [269] array_literal
array_literal ::= '[' array_element_list? ']'
# [270] array_element_list
array_element_list ::= array_element (',' array_element)*
# [271] array_element
array_element ::= argument | '_'
# [272] iuncta_expr
iuncta_expr ::= 'tuple' type_arguments '[' argument_list? ']'
# [273] json_literal
json_literal ::= '{' (json_member (',' json_member)*)? '}'
# [274] json_member
json_member ::= STRING ':' json_value
# [275] typed_constructor
typed_constructor ::= (type_annotation | hole_type) ('{' field_list? '}' construction_source? | json_literal) | '{' field_list '}' construction_source? | type_annotation '[' array_element_list? ']'
# [276] field_list
field_list ::= field_init (',' field_init)*
# [277] field_init
field_init ::= (field_key ('←' | '=') expression) | (field_key '↤' expression via_clause? inline_default?) | IDENTIFIER
# [278] field_key
field_key ::= IDENTIFIER | STRING | '[' expression ']'
# [279] construction_source
construction_source ::= NO_NEWLINE 'from' call_expr
# [280] json_value
json_value ::= json_object | json_array | json_string | json_number | 'true' | 'false' | 'null'
# [281] json_object
json_object ::= '{' (json_member (',' json_member)*)? '}'
# [282] json_array
json_array ::= '[' (json_value (',' json_value)*)? ']'
# [283] json_string
json_string ::= STRING
# [284] json_number
json_number ::= NUMBER
# [285] finge_expr
finge_expr ::= 'variant' qualified_ident ('{' field_list? '}')? ('∷' type_annotation)?
# [286] qualified_ident
qualified_ident ::= IDENTIFIER ('.' IDENTIFIER)*
# [287] praefixum_expr
praefixum_expr ::= 'comptime' block_stmt
# [288] scriptum_expr
scriptum_expr ::= 'format' '(' STRING (',' expression)* ')'
# [289] lege_expr
lege_expr ::= 'read' 'line'?
# [290] mapa_expr
mapa_expr ::= 'map' 'from' equality ('and' equality)* apud_clause? ('let' IDENTIFIER ('and' IDENTIFIER)*)? ('→' type_annotation)? block_stmt
# [291] reducta_head
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
# [292] reducta_expr
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight | reverse_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
# [293] reducta_op
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first' | IDENTIFIER
# [294] reducta_source
reducta_source ::= vel_rhs | implied_range_tight | reverse_range_tight
# [295] implied_range_tight
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
# [296] reverse_range_tight
reverse_range_tight ::= 'reverse' unary_expr ('‥' | '…' | 'exclusive') unary_expr ('step' unary_expr)?
# [297] reducta_group
reducta_group ::= 'per' (group_key | '[' expression (',' expression)* ']')
# [298] group_key
group_key ::= unary_expr
# [299] reducta_body
reducta_body ::= ('let' | 'mut') (array_pattern | IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)*) ('if' expression)* (block_stmt | '∴' expression)
# [300] carried_reducta_expr
carried_reducta_expr ::= 'reduce' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? 'carry' expression 'as' IDENTIFIER (('mut' | 'let') itera_binding)? ('if' expression)* (block_stmt | '∴' expression)
# [301] scan_expr
scan_expr ::= 'scan' 'via' scan_op ('total' ('inclusive' | 'exclusive'))? 'from' expression apud_clause scan_group? scan_order_clause? filum_clause 'let' IDENTIFIER conversio_tail? (block_stmt | '∴' expression)
# [302] scan_op
scan_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'first' | 'all' | 'any' | 'count' | IDENTIFIER
# [303] scan_group
scan_group ::= 'per' expression
# [304] scan_order_clause
scan_order_clause ::= 'order' ('asc' | 'desc')
# [305] sort_expr
sort_expr ::= 'sort' 'via' sort_direction ('from' | 'ref') expression sort_body?
# [306] sort_direction
sort_direction ::= 'asc' | 'desc' | IDENTIFIER
# [307] sort_body
sort_body ::= ('let' | 'mut') IDENTIFIER (block_stmt | '∴' expression)
# [308] filum_clause
filum_clause ::= 'thread' ('lane' | 'group' | 'ordered')
# [309] capta_expr
capta_expr ::= 'trap' block_stmt
# [310] object_pattern
object_pattern ::= '{' pattern_property (',' pattern_property)* '}'
# [311] pattern_property
pattern_property ::= 'rest'? IDENTIFIER ('as' IDENTIFIER)?
# [312] array_pattern
array_pattern ::= '[' array_pattern_element (',' array_pattern_element)* ']'
# [313] array_pattern_element
array_pattern_element ::= '?' | 'rest'? name_slot
# [314] nota_stmt
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
# [315] entry_header
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
# [316] incipit_stmt
incipit_stmt ::= 'main' entry_header block_stmt
# [317] probandum_decl
probandum_decl ::= 'describe' STRING proba_modifier* '{' probandum_body '}'
# [318] probandum_body
probandum_body ::= (praepara_block | probandum_decl | proba_stmt)*
# [319] proba_stmt
proba_stmt ::= 'test' STRING proba_modifier* 'async'? block_stmt
# [320] proba_modifier
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
# [321] praepara_block
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
# [322] fac_stmt
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause?
# [323] fac_modifier
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible' | 'pure' | 'readonly' | 'static'
# [324] sexp_ir_section
sexp_ir_section ::= (SEXP_HIR_MARKER | SEXP_MIR_MARKER | SEXP_KIR_MARKER | SEXP_LIR_MARKER) NEWLINE SEXP_IR_LINES
# [325] latex_explain_section
latex_explain_section ::= LATEX_EXPLAIN_MARKER NEWLINE LATEX_EXPLAIN_LINES
# [326] lean_section
lean_section ::= (LEAN_MODEL_MARKER | LEAN_PROOF_MARKER) NEWLINE LEAN_LINES
# [327] license_section
license_section ::= LICENSE_MARKER NEWLINE LICENSE_LINES
# [328] IDENTIFIER
IDENTIFIER ::=
# [329] MATH_WORD
MATH_WORD ::=
# [330] NUMBER
NUMBER ::=
# [331] NATURAL
NATURAL ::=
# [332] STRING
STRING ::=
# [333] ASCII_STRING
ASCII_STRING ::=
# [334] BACKTICK_STRING
BACKTICK_STRING ::=
# [335] OCTETI_STRING
OCTETI_STRING ::=
# [336] REGEX_TYPE_WORD
REGEX_TYPE_WORD ::=
# [337] REGEX_BODY
REGEX_BODY ::=
# [338] NEWLINE
NEWLINE ::=
# [339] WIDTH_MARKER
WIDTH_MARKER ::=
# [340] COMPLEX_WIDTH_SUGAR
COMPLEX_WIDTH_SUGAR ::=
# [341] LISTA_WIDTH_SUGAR
LISTA_WIDTH_SUGAR ::=
# [342] TENSOR_WIDTH_SUGAR
TENSOR_WIDTH_SUGAR ::=
# [343] SPARSA_WIDTH_SUGAR
SPARSA_WIDTH_SUGAR ::=
# [344] VECTOR_WIDTH_SUGAR
VECTOR_WIDTH_SUGAR ::=
# [345] MATRIX_WIDTH_SUGAR
MATRIX_WIDTH_SUGAR ::=
# [346] FRONTMATTER_DELIMITER
FRONTMATTER_DELIMITER ::=
# [347] TOML_LINES
TOML_LINES ::=
# [348] TOML_MARKER
TOML_MARKER ::=
# [349] FABER_MARKER
FABER_MARKER ::=
# [350] FABER_TEST_MARKER
FABER_TEST_MARKER ::=
# [351] STREAM_MARKER
STREAM_MARKER ::=
# [352] STREAM_LINES
STREAM_LINES ::=
# [353] LICENSE_MARKER
LICENSE_MARKER ::=
# [354] LICENSE_LINES
LICENSE_LINES ::=
# [355] LATEX_EXPLAIN_MARKER
LATEX_EXPLAIN_MARKER ::=
# [356] LATEX_EXPLAIN_LINES
LATEX_EXPLAIN_LINES ::=
# [357] SEXP_HIR_MARKER
SEXP_HIR_MARKER ::=
# [358] SEXP_MIR_MARKER
SEXP_MIR_MARKER ::=
# [359] SEXP_KIR_MARKER
SEXP_KIR_MARKER ::=
# [360] SEXP_LIR_MARKER
SEXP_LIR_MARKER ::=
# [361] SEXP_IR_LINES
SEXP_IR_LINES ::=
# [362] LEAN_MODEL_MARKER
LEAN_MODEL_MARKER ::=
# [363] LEAN_PROOF_MARKER
LEAN_PROOF_MARKER ::=
# [364] LEAN_LINES
LEAN_LINES ::=
# [365] ANNOTATION_NAME
ANNOTATION_NAME ::=
# [366] ANNOTATION_FIELD_NAME
ANNOTATION_FIELD_NAME ::=
# [367] NON_NEWLINE_TOKEN
NON_NEWLINE_TOKEN ::=
# [368] NO_NEWLINE
NO_NEWLINE ::=
```

Fetch list: https://faberlang.org/agents/index.md
