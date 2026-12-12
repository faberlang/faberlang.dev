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
statement ::= annotation* statement_core | kernel_decl | ad_handler_decl | nondum_functio_decl
# [011] ad_handler_decl
ad_handler_decl ::= annotation* ad_annotation annotation* functio_decl
# [012] nondum_functio_decl
nondum_functio_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [013] statement_core
statement_core ::= importa_decl | binding_decl | functio_decl | genus_decl | implendum_decl | typus_decl | ordo_decl | discretio_decl | schema_decl | si_stmt | dum_stmt | itera_stmt | elige_stmt | discerne_stmt | custodi_stmt | fac_stmt | redde_stmt | exspecta_stmt | cede_stmt | rumpe_stmt | perge_stmt | tacet_stmt | siste_stmt | iace_stmt | adfirma_stmt | requirit_stmt | reice_stmt | nota_stmt | incipit_stmt | ex_stmt | probandum_decl | proba_stmt | block_stmt | inc_dec_stmt | expr_stmt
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
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?
# [022] sit_decl
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?)
# [023] ref_decl
ref_decl ::= 'ref' concrete_type IDENTIFIER '←' expression
# [024] array_destruct
array_destruct ::= ('let' | 'mut') array_pattern ('←' (expression | await_rhs))
# [025] object_destruct
object_destruct ::= ('let' | 'mut') object_pattern ('←' (expression | await_rhs))
# [026] functio_decl
functio_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
# [027] kernel_decl
kernel_decl ::= annotation* 'kernel' IDENTIFIER generic_params? '(' param_list ')' func_modifier* kernel_mode? return_clause? alternate_exit_clause? statement_body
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
generic_param ::= float_param | decimal_param | signed_param | unsigned_param | bits_param | word_param | page_param | IDENTIFIER generic_bound? generic_type_default?
# [035] float_param
float_param ::= 'float' IDENTIFIER generic_type_default?
# [036] decimal_param
decimal_param ::= 'decimal' IDENTIFIER generic_type_default?
# [037] signed_param
signed_param ::= 'signed' IDENTIFIER generic_type_default?
# [038] unsigned_param
unsigned_param ::= 'unsigned' IDENTIFIER generic_type_default?
# [039] bits_param
bits_param ::= 'bits' IDENTIFIER generic_type_default?
# [040] word_param
word_param ::= 'word' IDENTIFIER generic_type_default?
# [041] page_param
page_param ::= 'page' IDENTIFIER generic_type_default?
# [042] size_param
size_param ::= 'size' IDENTIFIER generic_size_default?
# [043] policy_param
policy_param ::= 'via' IDENTIFIER generic_policy_domain? generic_policy_default?
# [044] generic_policy_domain
generic_policy_domain ::= '∈' (IDENTIFIER | '[' IDENTIFIER (',' IDENTIFIER)* ']')
# [045] generic_policy_default
generic_policy_default ::= '=' IDENTIFIER
# [046] generic_bound
generic_bound ::= 'implements' contract_ref ('∩' contract_ref)*
# [047] contract_ref
contract_ref ::= IDENTIFIER ('<' type_annotation (',' type_annotation)* '>')?
# [048] generic_type_default
generic_type_default ::= '=' type_annotation
# [049] generic_size_default
generic_size_default ::= '=' NATURAL
# [050] call_type_args
call_type_args ::= '<' call_type_arg (',' call_type_arg)* '>'
# [051] call_type_arg
call_type_arg ::= policy_arg | type_annotation | call_size_arg
# [052] policy_arg
policy_arg ::= 'via' (IDENTIFIER | '_')
# [053] call_size_arg
call_size_arg ::= NATURAL dimension_tail? | IDENTIFIER dimension_tail | spelled_lift | '[' figura_list? ']'
# [054] dimension_tail
dimension_tail ::= ('/' NATURAL)+ (('+' | '-') NATURAL)* | (('+' | '-') NATURAL)+
# [055] parameter
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
# [056] func_modifier
func_modifier ::= 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
# [057] callable_purity
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
# [058] callable_posture
callable_posture ::= ('async' 'generator'?) | 'generator'
# [059] return_clause
return_clause ::= '→' type_annotation
# [060] alternate_exit_clause
alternate_exit_clause ::= '⇥' type_annotation
# [061] ergo_joint
ergo_joint ::= 'then'
# [062] clausura_joint
clausura_joint ::= '∴'
# [063] clausura_expr
clausura_expr ::= compact_clausura_expr | clausura_legacy_expr
# [064] compact_clausura_expr
compact_clausura_expr ::= clausura_signature clausura_joint (expression | fac_block)
# [065] clausura_signature
clausura_signature ::= (clausura_param | '(' clausura_params? ')') callable_purity? return_clause? alternate_exit_clause?
# [066] fac_block
fac_block ::= 'do' fac_modifier* block_stmt cape_clause?
# [067] clausura_legacy_expr
clausura_legacy_expr ::= 'lambda' clausura_params? callable_purity? ('→' type_annotation)? (':' expression | block_stmt)
# [068] clausura_params
clausura_params ::= clausura_param (',' clausura_param)*
# [069] clausura_param
clausura_param ::= type_annotation name_slot
# [070] genus_decl
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
# [071] genus_member
genus_member ::= annotation* (genus_field_decl | functio_method_decl) | kernel_decl | nondum_method_decl
# [072] nondum_method_decl
nondum_method_decl ::= annotation* nondum_annotation annotation* 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [073] genus_field_decl
genus_field_decl ::= (('let' | 'mut') type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl | 'const' 'size' IDENTIFIER '=' const_init
# [074] genus_const_decl
genus_const_decl ::= 'const' type_annotation IDENTIFIER '=' const_init
# [075] field_decl
field_decl ::= (('let' | 'mut')? type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
# [076] functio_method_decl
functio_method_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
# [077] annotation
annotation ::= nucleum_annotation | faber_annotation | radix_annotation | braced_annotation | annotation_sugar
# [078] annotation_name
annotation_name ::= ANNOTATION_NAME | 'fragment'
# [079] braced_annotation
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
# [080] annotation_field_list
annotation_field_list ::= annotation_field (',' annotation_field)*
# [081] annotation_field
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
# [082] annotation_sugar
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
# [083] nucleum_annotation
nucleum_annotation ::= nucleum_sugar | nucleum_braced
# [084] nucleum_sugar
nucleum_sugar ::= '@' 'kernel' nucleum_modifier? NEWLINE
# [085] nucleum_braced
nucleum_braced ::= '@' 'kernel' '{' '}'
# [086] nucleum_modifier
nucleum_modifier ::= nucleum_tier
# [087] nucleum_tier
nucleum_tier ::= 'relaxed' | 'unsafe'
# [088] faber_annotation
faber_annotation ::= '@' 'faber' faber_directive NEWLINE?
# [089] faber_directive
faber_directive ::= faber_deprecated_directive | faber_diagnostic_directive | radix_directive
# [090] faber_deprecated_directive
faber_deprecated_directive ::= 'deprecated' (STRING STRING? | '{' annotation_field_list? '}')?
# [091] faber_diagnostic_directive
faber_diagnostic_directive ::= ('allow' | 'warn' | 'deny') '(' faber_diagnostic_target (',' faber_diagnostic_target)* ')'
# [092] faber_diagnostic_target
faber_diagnostic_target ::= IDENTIFIER ('-' IDENTIFIER)*
# [093] radix_annotation
radix_annotation ::= '@' 'radix' radix_directive NEWLINE?
# [094] radix_directive
radix_directive ::= 'lane' STRING | 'backward' STRING | 'contract' STRING | 'type' IDENTIFIER 'mut' concrete_type+
# [095] ad_annotation
ad_annotation ::= '@' 'answer' ASCII_STRING NEWLINE
# [096] nondum_annotation
nondum_annotation ::= '@' 'unstable' (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?) | '@' 'unstable' '{' annotation_field_list? '}'
# [097] implendum_decl
implendum_decl ::= 'interface' IDENTIFIER generic_params? '{' (implendum_size_decl | implendum_method_decl)* '}'
# [098] implendum_size_decl
implendum_size_decl ::= annotation* 'const' 'size' IDENTIFIER
# [099] implendum_method_decl
implendum_method_decl ::= annotation* 'fn' IDENTIFIER '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
# [100] typus_decl
typus_decl ::= 'type' IDENTIFIER generic_params? '=' type_annotation
# [101] ordo_decl
ordo_decl ::= 'enum' IDENTIFIER '{' enum_member (',' enum_member)* '}'
# [102] enum_member
enum_member ::= annotation* IDENTIFIER ('=' ('-'? NUMBER | STRING))?
# [103] discretio_decl
discretio_decl ::= 'union' IDENTIFIER generic_params? '{' union_fields? variant (',' variant)* '}'
# [104] union_fields
union_fields ::= annotation+ field_decl union_member*
# [105] union_member
union_member ::= annotation* field_decl
# [106] variant
variant ::= annotation* IDENTIFIER ('{' variant_fields '}')?
# [107] variant_fields
variant_fields ::= (type_annotation IDENTIFIER)*
# [108] schema_decl
schema_decl ::= 'schema' IDENTIFIER '{' (schema_column (NEWLINE schema_column)*)? '}'
# [109] schema_column
schema_column ::= 'column' type_annotation IDENTIFIER (':' IDENTIFIER)?
# [110] importa_decl
importa_decl ::= importa_record | importa_sugar
# [111] importa_record
importa_record ::= 'import' '{' import_field_list '}'
# [112] import_field_list
import_field_list ::= import_field (',' import_field)*
# [113] import_field
import_field ::= ex_field | visibilitas_field | nomen_field | ut_field | omnia_field
# [114] ex_field
ex_field ::= 'from' '=' STRING
# [115] visibilitas_field
visibilitas_field ::= 'visibility' '=' publica
# [116] nomen_field
nomen_field ::= 'name' '=' IDENTIFIER
# [117] ut_field
ut_field ::= 'as' '=' IDENTIFIER
# [118] omnia_field
omnia_field ::= 'all' '=' IDENTIFIER
# [119] importa_sugar
importa_sugar ::= 'import' 'from' STRING publica? (named_import | wildcard_import | selective_import)? | 'import' import_target STRING publica? (named_import | wildcard_import | selective_import)?
# [120] import_target
import_target ::= IDENTIFIER
# [121] publica
publica ::= 'public'
# [122] named_import
named_import ::= 'let' IDENTIFIER | IDENTIFIER ('as' IDENTIFIER)?
# [123] wildcard_import
wildcard_import ::= '*' 'as' IDENTIFIER
# [124] selective_import
selective_import ::= 'let' object_pattern | 'const' import_value_binding (',' import_value_binding)*
# [125] import_value_binding
import_value_binding ::= IDENTIFIER ('as' IDENTIFIER)?
# [126] type_annotation
type_annotation ::= union_hole_type | concrete_type
# [127] concrete_type
concrete_type ::= intersection_type ('∪' intersection_type)*
# [128] union_hole_type
union_hole_type ::= ('ref' | 'mut' | 'own' | 'copy')? '∪'
# [129] intersection_type
intersection_type ::= owned_type ('∩' owned_type)*
# [130] owned_type
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
# [131] base_type
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
# [132] param_int_type
param_int_type ::= ('signed' | 'unsigned') '[' figura ']'
# [133] param_float_type
param_float_type ::= 'float' '[' figura ',' figura (',' figura)? ']'
# [134] param_decimal_type
param_decimal_type ::= 'decimal' '[' figura (',' figura)? ']'
# [135] param_bits_type
param_bits_type ::= 'bits' '[' figura ']'
# [136] bounded_text_type
bounded_text_type ::= IDENTIFIER '[' figura ']'
# [137] failable_promissum_type
failable_promissum_type ::= IDENTIFIER '<' type_annotation alternate_exit_clause '>'
# [138] ratio_type
ratio_type ::= 'record' '<' ('*' | labeled_type_argument (',' labeled_type_argument)*) '>'
# [139] hole_type
hole_type ::= '_'
# [140] qualified_type
qualified_type ::= type_head ('.' IDENTIFIER)*
# [141] type_head
type_head ::= IDENTIFIER | 'wrapping'
# [142] type_arguments
type_arguments ::= '<' type_argument (',' type_argument)* '>'
# [143] type_argument
type_argument ::= labeled_type_argument | policy_arg | range_argument | sized_range_argument | spelled_lift | type_annotation | NATURAL | shape_suffix
# [144] labeled_type_argument
labeled_type_argument ::= IDENTIFIER ':' type_annotation
# [145] range_argument
range_argument ::= range_bound range_glyph range_bound
# [146] sized_range_argument
sized_range_argument ::= 'size' range_argument
# [147] range_glyph
range_glyph ::= '‥' | '…'
# [148] range_bound
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
# [149] width_type_sugar
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
# [150] shape_suffix
shape_suffix ::= '[' figura_list? ']'
# [151] figura
figura ::= spelled_lift | figura_product (('+' | '-') figura_product)*
# [152] spelled_lift
spelled_lift ::= 'size' lift_extent
# [153] lift_extent
lift_extent ::= '_' | NATURAL | '-' NATURAL | '(' figura ')' | IDENTIFIER | '[' figura_list? ']'
# [154] figura_product
figura_product ::= figura_primary ('/' NATURAL)*
# [155] figura_primary
figura_primary ::= '_' | NATURAL | IDENTIFIER | '[' figura_list? ']' | '(' figura ')'
# [156] figura_list
figura_list ::= (figura | range_argument) (',' (figura | range_argument))*
# [157] function_type
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
# [158] type_list
type_list ::= type_annotation (',' type_annotation)*
# [159] si_stmt
si_stmt ::= 'if' si_tail
# [160] si_tail
si_tail ::= expression arm ('elif' si_tail | secus_clause)?
# [161] secus_clause
secus_clause ::= 'else' else_arm
# [162] statement_body
statement_body ::= block_stmt | ergo_joint statement | '∴' expression
# [163] arm
arm ::= statement_body cape_clause?
# [164] else_arm
else_arm ::= statement_body cape_clause?
# [165] dum_stmt
dum_stmt ::= 'while' expression statement_body cape_clause?
# [166] itera_stmt
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? (('while' | 'until') expression)? ('if' expression)? statement_body cape_clause?
# [167] itera_clause
itera_clause ::= ('from' | 'range') expression ('with' expression)* | implied_range ('with' (implied_range | expression))* | unbounded_range
# [168] implied_range
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
# [169] unbounded_range
unbounded_range ::= '∞' ('step' additive_expr)?
# [170] itera_binding
itera_binding ::= array_pattern | object_pattern | name_slot conversio_expr? (('with' name_slot conversio_expr?) | (',' name_slot conversio_expr?))*
# [171] apud_clause
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
# [172] elige_stmt
elige_stmt ::= 'switch' expression '{' casu_elige_clause* ceterum_clause? '}' cape_clause?
# [173] casu_elige_clause
casu_elige_clause ::= 'case' expression (',' expression)* statement_body
# [174] ceterum_clause
ceterum_clause ::= 'default' statement_body
# [175] discerne_stmt
discerne_stmt ::= 'match' 'all'? discriminants '{' casu_variant_clause* ceterum_clause? '}'
# [176] discriminants
discriminants ::= subject_path ('with' subject_path)*
# [177] subject_path
subject_path ::= IDENTIFIER ('.' IDENTIFIER)*
# [178] casu_variant_clause
casu_variant_clause ::= 'case' patterns statement_body
# [179] patterns
patterns ::= pattern ('with' pattern)*
# [180] pattern
pattern ::= pattern_atom ('or' pattern_atom)*
# [181] pattern_atom
pattern_atom ::= '_' | negated_number | literal | type_pattern | (IDENTIFIER ut_pattern?)
# [182] negated_number
negated_number ::= '-' NUMBER
# [183] type_pattern
type_pattern ::= IDENTIFIER type_arguments? ut_pattern?
# [184] ut_pattern
ut_pattern ::= ('as' IDENTIFIER) | (('let' | 'mut') pattern_binding (',' pattern_binding)*)
# [185] pattern_binding
pattern_binding ::= (IDENTIFIER ('as' IDENTIFIER)?) | '?'
# [186] custodi_stmt
custodi_stmt ::= 'guard' '{' si_guard_clause+ '}'
# [187] si_guard_clause
si_guard_clause ::= 'if' expression statement_body
# [188] ex_stmt
ex_stmt ::= 'from' expression ('let' | 'mut') extract_fields
# [189] extract_fields
extract_fields ::= extract_field (',' extract_field)* (',' ceteri_field)? | ceteri_field
# [190] extract_field
extract_field ::= IDENTIFIER ('as' IDENTIFIER)?
# [191] ceteri_field
ceteri_field ::= 'rest' IDENTIFIER
# [192] redde_stmt
redde_stmt ::= 'return' ('thread' expression? | 'await' expression | expression?)
# [193] exspecta_stmt
exspecta_stmt ::= 'await' expression
# [194] await_rhs
await_rhs ::= 'await' expression
# [195] cede_stmt
cede_stmt ::= 'yield' ('await' expression | expression)
# [196] rumpe_stmt
rumpe_stmt ::= 'break'
# [197] perge_stmt
perge_stmt ::= 'continue'
# [198] tacet_stmt
tacet_stmt ::= 'pass'
# [199] siste_stmt
siste_stmt ::= 'stop'
# [200] iace_stmt
iace_stmt ::= iace_expr | iace_guarded_expr
# [201] iace_expr
iace_expr ::= ('throw' | 'panic') expression
# [202] iace_guarded_expr
iace_guarded_expr ::= ('throw' | 'panic') expression NO_NEWLINE 'if' expression
# [203] cape_clause
cape_clause ::= 'catch' IDENTIFIER block_stmt
# [204] adfirma_stmt
adfirma_stmt ::= 'assert' expression ('panic' expression)?
# [205] requirit_stmt
requirit_stmt ::= 'require' expression 'throw' expression
# [206] reice_stmt
reice_stmt ::= 'reject' expression 'throw' expression
# [207] expression
expression ::= assignment
# [208] transfer
transfer ::= ternary ('⇇' ternary)?
# [209] value_marker
value_marker ::= 'own' | 'copy'
# [210] assignment
assignment ::= transfer ('←' ('copy'? assignment | await_rhs) | ('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?)?
# [211] inc_dec_stmt
inc_dec_stmt ::= place ('↑' | '↓')
# [212] place
place ::= call_expr
# [213] ternary
ternary ::= 'when' aut_expr 'then' expression 'else' ternary | aut_expr ('✓' expression '✗' ternary)?
# [214] aut_expr
aut_expr ::= et_expr (('or') et_expr)*
# [215] et_expr
et_expr ::= equality (('and') equality)*
# [216] equality
equality ::= comparison equality_tail*
# [217] equality_tail
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
# [218] comparison
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
# [219] format_expr
format_expr ::= bitwise_or_expr ('¶' STRING)?
# [220] bitwise_or_expr
bitwise_or_expr ::= bitwise_xor_expr ('∨' bitwise_xor_expr)*
# [221] bitwise_xor_expr
bitwise_xor_expr ::= bitwise_and_expr ('⊻' bitwise_and_expr)*
# [222] bitwise_and_expr
bitwise_and_expr ::= shift_expr ('∧' shift_expr)*
# [223] shift_expr
shift_expr ::= range_expr (('⇐' | '⇒') range_expr)*
# [224] range_expr
range_expr ::= additive_expr range_tail?
# [225] range_tail
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
# [226] additive_expr
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
# [227] multiplicative_expr
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
# [228] vel_expr
vel_expr ::= unary_expr (('coalesce' | '⁇') 'each'? vel_rhs)*
# [229] vel_rhs
vel_rhs ::= unary_expr vel_range_tail?
# [230] vel_range_tail
vel_range_tail ::= ('‥' | '…') unary_expr ('step' unary_expr)?
# [231] unary_expr
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
# [232] rounding_expr
rounding_expr ::= '⌊' expression ('⌋' | '⌉') | '⌈' expression '⌉'
# [233] gradient_expr
gradient_expr ::= call_expr ('∇' gradient_selection?)?
# [234] gradient_selection
gradient_selection ::= '[' gradient_place (',' gradient_place)* ']'
# [235] gradient_place
gradient_place ::= expression
# [236] cast_expr
cast_expr ::= gradient_expr ('∷' type_annotation | conversio_expr | '↠' type_annotation via_clause? inline_default?)* inline_default?
# [237] conversio_expr
conversio_expr ::= conversio_tail
# [238] conversio_tail
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
# [239] via_clause
via_clause ::= NO_NEWLINE 'via' NO_NEWLINE IDENTIFIER
# [240] inline_default
inline_default ::= '⊥' unary_expr
# [241] call_expr
call_expr ::= primary (call_suffix | member_suffix | transpose_suffix | imaginary_suffix | optional_suffix | non_null_suffix)*
# [242] call_suffix
call_suffix ::= call_type_args? '(' argument_list ')'
# [243] member_suffix
member_suffix ::= '.' IDENTIFIER | '[' expression ']'
# [244] transpose_suffix
transpose_suffix ::= '⊺'
# [245] imaginary_suffix
imaginary_suffix ::= 'ⅈ'
# [246] optional_suffix
optional_suffix ::= '?' NO_NEWLINE IDENTIFIER | '?[' expression ']' | '?(' argument_list ')'
# [247] non_null_suffix
non_null_suffix ::= '!' NO_NEWLINE IDENTIFIER | '![' expression ']' | '!(' argument_list ')'
# [248] argument_list
argument_list ::= (argument (',' argument)*)?
# [249] argument
argument ::= template_argument | (call_marker | 'axis')? 'spread'? expression
# [250] call_marker
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
# [251] template_argument
template_argument ::= 'spread'? IDENTIFIER ':' expression
# [252] literal
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
# [253] regex_literal
regex_literal ::= REGEX_TYPE_WORD NO_NEWLINE REGEX_BODY | '_' NO_NEWLINE REGEX_BODY
# [254] primary
primary ::= IDENTIFIER | literal | regex_literal | 'self' | array_literal | json_literal | typed_constructor | iuncta_expr | ad_expr | clausura_expr | praefixum_expr | scriptum_expr | lege_expr | reducta_expr | carried_reducta_expr | mapa_expr | scan_expr | sort_expr | capta_expr | '(' expression ')'
# [255] ad_expr
ad_expr ::= 'call' ASCII_STRING ad_opener?
# [256] ad_opener
ad_opener ::= '(' expression ')'
# [257] array_literal
array_literal ::= '[' array_element_list? ']'
# [258] array_element_list
array_element_list ::= array_element (',' array_element)*
# [259] array_element
array_element ::= argument | '_'
# [260] iuncta_expr
iuncta_expr ::= 'tuple' type_arguments '[' argument_list? ']'
# [261] json_literal
json_literal ::= '{' (json_member (',' json_member)*)? '}'
# [262] json_member
json_member ::= STRING ':' json_value
# [263] typed_constructor
typed_constructor ::= (type_annotation | hole_type) ('{' field_list? '}' construction_source? | json_literal) | '{' field_list '}' construction_source? | type_annotation '[' array_element_list? ']'
# [264] field_list
field_list ::= field_init (',' field_init)*
# [265] field_init
field_init ::= (field_key ('←' | '=') expression) | (field_key '↤' expression via_clause? inline_default?) | IDENTIFIER
# [266] field_key
field_key ::= IDENTIFIER | STRING | '[' expression ']'
# [267] construction_source
construction_source ::= NO_NEWLINE 'from' call_expr
# [268] json_value
json_value ::= json_object | json_array | json_string | json_number | 'true' | 'false' | 'null'
# [269] json_object
json_object ::= '{' (json_member (',' json_member)*)? '}'
# [270] json_array
json_array ::= '[' (json_value (',' json_value)*)? ']'
# [271] json_string
json_string ::= STRING
# [272] json_number
json_number ::= NUMBER
# [273] finge_expr
finge_expr ::= 'variant' qualified_ident ('{' field_list? '}')? ('∷' type_annotation)?
# [274] qualified_ident
qualified_ident ::= IDENTIFIER ('.' IDENTIFIER)*
# [275] praefixum_expr
praefixum_expr ::= 'comptime' block_stmt
# [276] scriptum_expr
scriptum_expr ::= 'format' '(' STRING (',' expression)* ')'
# [277] lege_expr
lege_expr ::= 'read' 'line'?
# [278] mapa_expr
mapa_expr ::= 'map' 'from' equality ('and' equality)* apud_clause? ('let' IDENTIFIER ('and' IDENTIFIER)*)? ('→' type_annotation)? block_stmt
# [279] reducta_head
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
# [280] reducta_expr
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
# [281] reducta_op
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first' | IDENTIFIER
# [282] reducta_source
reducta_source ::= vel_rhs | implied_range_tight
# [283] implied_range_tight
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
# [284] reducta_group
reducta_group ::= 'per' (group_key | '[' expression (',' expression)* ']')
# [285] group_key
group_key ::= unary_expr
# [286] reducta_body
reducta_body ::= ('let' | 'mut') IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)* ('if' expression)* (block_stmt | '∴' expression)
# [287] carried_reducta_expr
carried_reducta_expr ::= 'reduce' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? 'carry' expression 'as' IDENTIFIER (('mut' | 'let') itera_binding)? ('if' expression)* (block_stmt | '∴' expression)
# [288] scan_expr
scan_expr ::= 'scan' 'via' scan_op ('total' ('inclusive' | 'exclusive'))? 'from' expression apud_clause scan_group? scan_order_clause? filum_clause 'let' IDENTIFIER conversio_tail? (block_stmt | '∴' expression)
# [289] scan_op
scan_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'first' | 'all' | 'any' | 'count' | IDENTIFIER
# [290] scan_group
scan_group ::= 'per' expression
# [291] scan_order_clause
scan_order_clause ::= 'order' ('asc' | 'desc')
# [292] sort_expr
sort_expr ::= 'sort' 'via' sort_direction ('from' | 'ref') expression sort_body?
# [293] sort_direction
sort_direction ::= 'asc' | 'desc' | IDENTIFIER
# [294] sort_body
sort_body ::= ('let' | 'mut') IDENTIFIER (block_stmt | '∴' expression)
# [295] filum_clause
filum_clause ::= 'thread' ('lane' | 'group' | 'ordered')
# [296] capta_expr
capta_expr ::= 'trap' block_stmt
# [297] object_pattern
object_pattern ::= '{' pattern_property (',' pattern_property)* '}'
# [298] pattern_property
pattern_property ::= 'rest'? IDENTIFIER ('as' IDENTIFIER)?
# [299] array_pattern
array_pattern ::= '[' array_pattern_element (',' array_pattern_element)* ']'
# [300] array_pattern_element
array_pattern_element ::= '?' | 'rest'? name_slot
# [301] nota_stmt
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
# [302] entry_header
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
# [303] incipit_stmt
incipit_stmt ::= 'main' entry_header block_stmt
# [304] probandum_decl
probandum_decl ::= 'describe' STRING proba_modifier* '{' probandum_body '}'
# [305] probandum_body
probandum_body ::= (praepara_block | probandum_decl | proba_stmt)*
# [306] proba_stmt
proba_stmt ::= 'test' STRING proba_modifier* block_stmt
# [307] proba_modifier
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
# [308] praepara_block
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
# [309] fac_stmt
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause? ('while' expression)?
# [310] fac_modifier
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible' | 'pure' | 'readonly' | 'static'
# [311] sexp_ir_section
sexp_ir_section ::= (SEXP_HIR_MARKER | SEXP_MIR_MARKER | SEXP_KIR_MARKER | SEXP_LIR_MARKER) NEWLINE SEXP_IR_LINES
# [312] latex_explain_section
latex_explain_section ::= LATEX_EXPLAIN_MARKER NEWLINE LATEX_EXPLAIN_LINES
# [313] lean_section
lean_section ::= (LEAN_MODEL_MARKER | LEAN_PROOF_MARKER) NEWLINE LEAN_LINES
# [314] license_section
license_section ::= LICENSE_MARKER NEWLINE LICENSE_LINES
# [315] IDENTIFIER
IDENTIFIER ::=
# [316] MATH_WORD
MATH_WORD ::=
# [317] NUMBER
NUMBER ::=
# [318] NATURAL
NATURAL ::=
# [319] STRING
STRING ::=
# [320] ASCII_STRING
ASCII_STRING ::=
# [321] BACKTICK_STRING
BACKTICK_STRING ::=
# [322] OCTETI_STRING
OCTETI_STRING ::=
# [323] REGEX_TYPE_WORD
REGEX_TYPE_WORD ::=
# [324] REGEX_BODY
REGEX_BODY ::=
# [325] NEWLINE
NEWLINE ::=
# [326] WIDTH_MARKER
WIDTH_MARKER ::=
# [327] COMPLEX_WIDTH_SUGAR
COMPLEX_WIDTH_SUGAR ::=
# [328] LISTA_WIDTH_SUGAR
LISTA_WIDTH_SUGAR ::=
# [329] TENSOR_WIDTH_SUGAR
TENSOR_WIDTH_SUGAR ::=
# [330] SPARSA_WIDTH_SUGAR
SPARSA_WIDTH_SUGAR ::=
# [331] VECTOR_WIDTH_SUGAR
VECTOR_WIDTH_SUGAR ::=
# [332] MATRIX_WIDTH_SUGAR
MATRIX_WIDTH_SUGAR ::=
# [333] FRONTMATTER_DELIMITER
FRONTMATTER_DELIMITER ::=
# [334] TOML_LINES
TOML_LINES ::=
# [335] TOML_MARKER
TOML_MARKER ::=
# [336] FABER_MARKER
FABER_MARKER ::=
# [337] FABER_TEST_MARKER
FABER_TEST_MARKER ::=
# [338] STREAM_MARKER
STREAM_MARKER ::=
# [339] STREAM_LINES
STREAM_LINES ::=
# [340] LICENSE_MARKER
LICENSE_MARKER ::=
# [341] LICENSE_LINES
LICENSE_LINES ::=
# [342] LATEX_EXPLAIN_MARKER
LATEX_EXPLAIN_MARKER ::=
# [343] LATEX_EXPLAIN_LINES
LATEX_EXPLAIN_LINES ::=
# [344] SEXP_HIR_MARKER
SEXP_HIR_MARKER ::=
# [345] SEXP_MIR_MARKER
SEXP_MIR_MARKER ::=
# [346] SEXP_KIR_MARKER
SEXP_KIR_MARKER ::=
# [347] SEXP_LIR_MARKER
SEXP_LIR_MARKER ::=
# [348] SEXP_IR_LINES
SEXP_IR_LINES ::=
# [349] LEAN_MODEL_MARKER
LEAN_MODEL_MARKER ::=
# [350] LEAN_PROOF_MARKER
LEAN_PROOF_MARKER ::=
# [351] LEAN_LINES
LEAN_LINES ::=
# [352] ANNOTATION_NAME
ANNOTATION_NAME ::=
# [353] ANNOTATION_FIELD_NAME
ANNOTATION_FIELD_NAME ::=
# [354] NON_NEWLINE_TOKEN
NON_NEWLINE_TOKEN ::=
# [355] NO_NEWLINE
NO_NEWLINE ::=
```

Fetch list: https://faberlang.org/agents/index.md
