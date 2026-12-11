# Locales

One source file uses one locale pack. The files in this canon are English.
Keywords, types, and library members in a file come from that pack.

```faber locale=en
import from "norma:console"

# English source.
main {
    console.print("en")
}
```

Do not write `//` (rejected as `E0082`). A `#` comment may stand on its own
line or trail a complete statement or opening `{`; putting `#` inside an
unfinished expression is rejected as `E0085`.

Everything below is the cross-language table, generated from the eight locale
packs so it cannot drift from the compiler by hand.

A program writes the spelling in its own locale's column. English is the spelling
this canon writes. The Latin column is the canonical name, which the compiler also
uses as its internal identity; it is otherwise one locale among eight. Read a row
across to translate a term; read a column down to translate a program. A blank
cell means that locale's pack declares no spelling for the term, which for the
six translations is the signal that the packs disagree; the contested rows are
listed at the end.

## Keywords

| English | Latin | ar | de | es | fr | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `all` | `omnia` | `الكل` | `alle` | `todos` | `tous` | `सभी` | `todos` | `все` | `ทั้งหมด` | `tất_cả` | `全部` | `全部` |
| `allow` | `permitte` | `اسمح` | `erlaube` | `permitir` | `autoriser` | `अनुमति` | `permita` | `разреши` | `อนุญาต` | `cho_phép` | `允许` | `允許` |
| `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` |
| `and` | `et` | `و` | `und` | `y` | `et` | `और` | `e` | `и` | `และ` | `và` | `且` | `且` |
| `annotation` | `annotatio` | `تعليق_توضيحي` | `anmerkung` | `anotación` | `annotation` | `टीका` | `anotação` | `аннотация` | `คำอธิบายประกอบ` | `chú_thích` | `注解` | `註解` |
| `answer` | `responsum` | `أجب` | `antwort` | `responder` | `répondre` | `उत्तर` | `responda` | `ответ` | `ตอบ` | `trả_lời` | `应答` | `應答` |
| `any` | `quilibet` | `أي` | `irgendein` | `alguno` | `existe` | `कोई` | `algum` | `любой` | `ใดก็ได้` | `bất_kỳ` | `任一` | `任一` |
| `argmax` | `argmaxima` | `فهرس_الأكبر` | `argmax` | `argmáx` | `argmax` | `argmax` | `argmáx` | `аргмакс` | `ดัชนีค่าสูงสุด` | `argmax` | `最大值索引` | `最大值索引` |
| `argmin` | `argminima` | `فهرس_الأصغر` | `argmin` | `argmín` | `argmin` | `argmin` | `argmín` | `аргмин` | `ดัชนีค่าต่ําสุด` | `argmin` | `最小值索引` | `最小值索引` |
| `args` | `argumenta` | `وسائط` | `argumente` | `argumentos` | `arguments` | `तर्क` | `argumentos` | `аргументы` | `อาร์กิวเมนต์` | `đối_số` | `参数` | `引數` |
| `as` | `ut` | `كـ` | `als` | `como` | `comme` | `रूपमें` | `como` | `как` | `ในชื่อ` | `như` | `作为` | `作為` |
| `asc` | `ascendens` | `تصاعدي` | `aufsteigend` | `ascendente` | `croissant` | `आरोही` | `crescente` | `возрастание` | `น้อยไปมาก` | `tăng_dần` | `升序` | `升序` |
| `assert` | `adfirma` | `أكد` | `prüfe` | `afirmar` | `affirmer` | `पुष्टि` | `afirme` | `утверди` | `ยืนยัน` | `khẳng_định` | `断言` | `斷言` |
| `async` | `fiet` | `غيرمتزامن` | `asynchron` | `asíncrono` | `asynchrone` | `async` | `assíncrono` | `асинхронный` | `อะซิงก์` | `async` | `异步` | `異步` |
| `async_setup` | `praeparabit` | `سيهيئ` | `asynchronaufbau` | `preparará` | `préparera` | `पूर्वतैयारasync` | `preparará` | `подготовит` | `จะเตรียม` | `sẽ_chuẩn_bị` | `异步备置` | `準備非同步` |
| `async_teardown` | `postparabit` | `سيلحق` | `asynchronabbau` | `desmontará` | `nettoiera` | `पश्चतैयारasync` | `desmontará` | `очистит` | `จะหลังเตรียม` | `sẽ_sau_chuẩn_bị` | `异步收尾` | `後置準備非同步` |
| `at` | `apud` | `عند` | `bei` | `en` | `à` | `पर` | `em` | `при` | `ที่` | `tại` | `在` | `在` |
| `await` | `exspecta` | `انتظر` | `warte` | `esperar` | `attendre` | `रुको` | `aguarde` | `жди` | `รอทิ้ง` | `đợi_bỏ` | `等弃` | `等棄` |
| `axis` | `axis` | `محور` | `achse` | `eje` | `axe` | `अक्ष` | `eixo` | `ось` | `แกน` | `trục` | `轴` | `軸` |
| `batch` | `gregatim` | `دفعة` | `stapelweise` | `lote` | `lot` | `बैच` | `lote` | `пакетно` | `เป็นชุด` | `theo_lô` | `批量` | `批量` |
| `be` | `be` | `be` | `be` | `be` | `be` | `be` | `be` | `старший` | `be` | `be` | `大端` | `大端` |
| `bench` | `metior` | `قس` | `messen` | `medir` | `mesurer` | `मापो` | `meça` | `замер` | `วัด` | `đo_lường` | `计量` | `測量` |
| `between` | `inter` | `بين` | `zwischen` | `entre` | `entre` | `बीच` | `entre` | `между` | `ระหว่าง` | `giữa` | `间` | `之間` |
| `bin` | `bin` | `ثنائي` | `bin` | `bin` | `bin` | `bin` | `binário` | `двоичный` | `ฐานสอง` | `nhị_phân` | `二进制` | `二進位` |
| `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` |
| `bits` | `bits` | `بتات` | `bits` | `bits` | `bits` | `बिट` | `bits` | `биты` | `บิต` | `bit` | `位` | `位元` |
| `break` | `rumpe` | `اكسر` | `abbruch` | `romper` | `rompre` | `तोड़ो` | `interrompa` | `прерви` | `หยุด` | `dừng` | `中断` | `中斷` |
| `call` | `ad` | `اتصل` | `aufruf` | `llamar` | `appeler` | `सेवा` | `chame` | `вызов` | `ถึง` | `gọi` | `调用` | `端點` |
| `capture` | `captura` | `التقاط` | `erfassend` | `captura` | `capturant` | `ग्रहण` | `captura` | `захват` | `จับค่า` | `thu_giữ` | `截获` | `截獲` |
| `carry` | `fer` | `احمل` | `übertrag` | `llevar` | `retenue` | `वहन` | `carregue` | `перенос` | `พก` | `mang` | `携带` | `攜帶` |
| `case` | `casu` | `حالة` | `fall` | `caso` | `cas` | `स्थिति` | `caso` | `случай` | `กรณี` | `trường_hợp` | `情况` | `分支` |
| `catch` | `cape` | `التقط` | `fange` | `capturar` | `attraper` | `पकड़ो` | `capture` | `поймай` | `จับ` | `bắt` | `捕获` | `捕捉` |
| `causal` | `causal` | `causal` | `kausal` | `causal` | `causal` | `causal` | `causal` | `причинный` | `causal` | `causal` | `causal` | `causal` |
| `ceil` | `ceil` | `تقريب_لأعلى` | `aufrunden` | `techo` | `plafond` | `ऊपर_पूर्णांक` | `teto` | `вверх` | `ปัดขึ้น` | `làm_tròn_lên` | `向上取整` | `向上取整` |
| `class` | `genus` | `صنف` | `klasse` | `clase` | `classe` | `वर्ग` | `classe` | `класс` | `ชนิด` | `kiểu` | `类` | `類型` |
| `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `консоль` | `cli` | `cli` | `命令行` | `命令行` |
| `coalesce` | `vel` | `عوض` | `sonstwert` | `suplir` | `coalescer` | `डिफ़ॉल्ट` | `coalesça` | `либо` | `หรือว่าง` | `hoặc_nếu_rỗng` | `兜底` | `或取` |
| `code` | `code` | `رمز` | `codepunkt` | `código` | `code` | `कोड` | `código` | `код` | `รหัส` | `mã` | `码点` | `碼點` |
| `column` | `columna` | `عمود` | `spalte` | `columna` | `colonne` | `कॉलम` | `coluna` | `столбец` | `คอลัมน์` | `cột` | `列` | `欄位` |
| `command` | `imperium` | `أمر` | `befehl` | `comando` | `commande` | `आदेश` | `comando` | `команда` | `คำสั่ง` | `lệnh` | `命令` | `命令` |
| `commands` | `imperia` | `أوامر` | `befehle` | `comandos` | `commandes` | `आदेश_सूची` | `comandos` | `команды` | `ชุดคำสั่ง` | `các_lệnh` | `命令集` | `命令集` |
| `comptime` | `praefixum` | `بادئة` | `kompilierzeit` | `compilación` | `précalcul` | `उपसर्ग` | `compilação` | `предвычисление` | `นำหน้า` | `tiền_tố` | `前缀` | `前綴` |
| `const` | `fixum` | `ثابت` | `konstante` | `constante` | `constante` | `स्थिर` | `constante` | `константа` | `คงที่` | `hằng` | `常量` | `定值` |
| `continue` | `perge` | `تابع` | `weiter` | `continuar` | `continuer` | `जारी` | `continue` | `продолжи` | `ไปต่อ` | `tiếp` | `继续` | `繼續` |
| `conversion` | `conversio` | `تحويل` | `umwandlung` | `conversión` | `conversion` | `रूपांतरण` | `conversão` | `преобразование` | `การแปลง` | `chuyển_đổi` | `转换` | `轉換` |
|  | `conversion` | `حوّل` | `konvertierung` | `convertir` | `convertir` | `बदलें` | `converter` | `конверсия` | `แปลง` | `chuyển` | `变换` | `變換` |
| `copy` | `exemplum` | `نسخة` | `kopie` | `copiar` | `copier` | `प्रतिलिपि` | `cópia` | `копия` | `สำเนา` | `sao_chép` | `拷贝` | `拷貝` |
| `count` | `numeratio` | `العدّ` | `anzahl` | `conteo` | `compte` | `गिनती` | `contagem` | `счет` | `นับ` | `đếm` | `计数` | `計數` |
| `cursor` | `cursor` | `cursor` | `cursor` | `cursor` | `curseur` | `संकेतक` | `cursor` | `курсор` | `เคอร์เซอร์` | `con_trỏ` | `迭代器` | `迭代器` |
| `debug` | `vide` | `شاهد` | `diagnose` | `depurar` | `déboguer` | `देखो` | `depure` | `отладь` | `ดู` | `xem` | `查看` | `檢視` |
| `default` | `ceterum` | `افتراضي` | `standard` | `defecto` | `défaut` | `अन्यतम` | `padrão` | `прочее` | `อื่น` | `mặc_định` | `默认` | `預設` |
| `deny` | `nega` | `امنع` | `verbiete` | `denegar` | `interdire` | `निषेध` | `negue` | `запрети` | `ห้าม` | `cấm` | `禁止` | `禁止` |
| `deprecated` | `obsoletum` | `مهجور` | `veraltet` | `obsoleto` | `obsolète` | `अप्रचलित` | `obsoleto` | `устарело` | `เลิกใช้` | `lỗi_thời` | `已弃用` | `已棄用` |
| `desc` | `descendens` | `تنازلي` | `absteigend` | `descendente` | `décroissant` | `अवरोही` | `decrescente` | `убывание` | `มากไปน้อย` | `giảm_dần` | `降序` | `降序` |
| `describe` | `probandum` | `مختبر` | `beschreibe` | `describir` | `décrire` | `परीक्षणसमूह` | `descreva` | `опиши` | `ทดสอบชุด` | `đối_tượng_kiểm_thử` | `验题` | `測試規格` |
| `description` | `descriptio` | `وصف` | `beschreibung` | `descripción` | `description` | `विवरण` | `descrição` | `описание` | `คำอธิบาย` | `mô_tả` | `描述` | `描述` |
| `device` | `machina` | `جهاز` | `gerät` | `dispositivo` | `périphérique` | `उपकरण` | `dispositivo` | `устройство` | `อุปกรณ์` | `thiết_bị` | `设备` | `裝置` |
| `do` | `fac` | `افعل` | `tue` | `hacer` | `faire` | `करो` | `faça` | `делай` | `ทำ` | `làm` | `执行` | `執行` |
| `each` | `singula` | `فرادى` | `jedes` | `cada` | `chaque` | `प्रत्येक` | `cada` | `каждый` | `แต่ละ` | `từng` | `逐项` | `逐項` |
| `elif` | `sin` | `وإلاإذا` | `sonstwenn` | `sino_si` | `sinon_si` | `अन्यथायदि` | `senão_se` | `иначе_если` | `ถ้าไม่ก็` | `nếukhôngthì` | `否则如果` | `否則若` |
| `eligible` | `idonea` | `مؤهل` | `geeignet` | `elegible` | `éligible` | `योग्य` | `elegível` | `пригодный` | `เข้าเกณฑ์` | `đủ_điều_kiện` | `合格` | `合格` |
| `else` | `secus` | `وإلا` | `sonst` | `sino` | `sinon` | `अन्यथा` | `senão` | `иначе` | `มิฉะนั้น` | `khác` | `否则` | `否則` |
| `embed` | `insere` | `تضمين` | `einbetten` | `incrustar` | `incorporer` | `अंतःस्थापित` | `embuta` | `встрой` | `ฝัง` | `nhúng` | `嵌入` | `嵌入` |
| `empty` | `vacua` | `فارغ` | `leer` | `vacía` | `vide` | `खाली` | `vazio` | `пусто` | `เซตว่าง` | `tập_rỗng` | `空集` | `空集` |
| `enum` | `ordo` | `ترتيب` | `aufzählung` | `enumeración` | `énumération` | `क्रम` | `enumeração` | `перечисление` | `ลำดับ` | `liệt_kê` | `枚举` | `列舉` |
| `errors` | `errata` | `مخطئ` | `fehlerfälle` | `errores` | `erreurs` | `त्रुटि` | `erros` | `ошибки` | `ข้อผิดพลาด` | `lỗi` | `勘误` | `錯誤` |
| `exclusive` | `ante` | `قبل` | `exklusiv` | `excluyente` | `exclusif` | `पहले` | `exclusivo` | `исключая` | `ก่อน` | `trước` | `迄` | `之前` |
| `exclusive` | `exclusive` | `exclusive` | `exklusiv` | `excluyente` | `exclusif` | `exclusive` | `exclusivo` | `исключая` | `exclusive` | `exclusive` | `exclusive` | `exclusive` |
| `exit` | `exitus` | `مخرج` | `beenden` | `salir` | `sortie` | `निर्गम` | `saída` | `выход` | `ทางออก` | `thoát` | `退出` | `出口` |
| `expect_failure` | `erratur` | `توقع_الفشل` | `sollscheitern` | `fallará` | `échec` | `अपेक्षित_विफलता` | `falhará` | `откажет` | `คาดหวัง_ล้มเหลว` | `mong_đợi_thất_bại` | `预期失败` | `預期失敗` |
| `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `фабер` | `faber` | `faber` | `faber` | `faber` |
| `false` | `falsum` | `خطأ` | `falsch` | `falso` | `faux` | `असत्य` | `falso` | `ложь` | `เท็จ` | `sai` | `假` | `假` |
| `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` |
| `first` | `prima` | `الأول` | `erstes` | `primero` | `premier` | `पहला` | `primeiro` | `первый` | `ตัวแรก` | `đầu_tiên` | `第一个` | `第一個` |
| `flaky` | `fragilis` | `هش` | `anfällig` | `frágil` | `fragile` | `नाज़ुक` | `instável` | `хрупкий` | `เปราะบาง` | `mong_manh` | `易碎` | `脆弱` |
| `floor` | `floor` | `تقريب_لأسفل` | `abrunden` | `piso` | `plancher` | `नीचे_पूर्णांक` | `piso` | `вниз` | `ปัดลง` | `làm_tròn_xuống` | `向下取整` | `向下取整` |
| `fn` | `functio` | `دالة` | `funktion` | `función` | `fonction` | `फलन` | `função` | `функция` | `ฟังก์ชัน` | `hàm` | `函数` | `函式` |
| `for` | `itera` | `كرر` | `für` | `iterar` | `pour` | `दोहराओ` | `para` | `для` | `วน` | `lặp` | `遍历` | `遍歷` |
| `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` |
| `format` | `scriptum` | `حرر` | `formatiere` | `formatear` | `formater` | `लिखित` | `formate` | `формат` | `จารึก` | `văn_bản_hóa` | `格式化` | `格式文字` |
| `fragment` | `fragment` | `جزء` | `fragment` | `fragmento` | `fragment` | `खंड` | `fragmento` | `фрагмент` | `ส่วนย่อย` | `mảnh` | `片段` | `片段` |
| `from` | `ex` | `من` | `aus` | `desde` | `de` | `सेवन` | `de` | `из` | `ออก` | `từ` | `取自` | `取自` |
| `full` | `full` | `full` | `voll` | `completo` | `complet` | `full` | `completo` | `полный` | `full` | `full` | `full` | `full` |
| `future` | `futura` | `مستقبل` | `zukunft` | `futuro` | `futur` | `भविष्य` | `futuro` | `будущее` | `อนาคต` | `tương_lai` | `未来` | `未來` |
| `generator` | `fiunt` | `مولد` | `generator` | `generador` | `générateur` | `जनक` | `gerador` | `генератор` | `สตรีม` | `sinh` | `流` | `流` |
| `global` | `ubique` | `عمومي` | `global` | `global` | `global` | `वैश्विक` | `global` | `глобальный` | `โกลบอล` | `toàn_cục` | `全局` | `全局` |
| `guard` | `custodi` | `احرس` | `wächter` | `custodiar` | `garde` | `रक्षक` | `guarda` | `огради` | `คุ้มครอง` | `canh_gác` | `守护` | `守衛` |
| `half` | `half` | `half` | `halb` | `mitad` | `moitié` | `half` | `metade` | `половина` | `half` | `half` | `half` | `half` |
| `half_even` | `half_even` | `نصف_زوجي` | `geraderunden` | `bancario` | `bancaire` | `अर्ध_सम` | `bancário` | `банковское` | `ปัดครึ่งเป็นคู่` | `nửa_chẵn` | `半数取偶` | `半數取偶` |
| `hex` | `hex` | `ست_عشري` | `hex` | `hex` | `hex` | `hex` | `hexa` | `шестнадцатеричный` | `ฐานสิบหก` | `thập_lục_phân` | `十六进制` | `十六進位` |
| `if` | `si` | `إذا` | `wenn` | `si` | `si` | `यदि` | `se` | `если` | `ถ้า` | `nếu` | `如果` | `若` |
| `implements` | `implet` | `حقق` | `implementiert` | `implementa` | `implémente` | `लागूकरता` | `implementa` | `реализует` | `เติมเต็ม` | `thực_thi` | `实现` | `實作` |
| `import` | `importa` | `استورد` | `importiere` | `importar` | `importer` | `आयात` | `importe` | `импорт` | `นำเข้า` | `nhập` | `导入` | `匯入` |
| `inclusive` | `inclusive` | `inclusive` | `inklusiv` | `incluyente` | `inclusif` | `inclusive` | `inclusivo` | `включая` | `inclusive` | `inclusive` | `inclusive` | `inclusive` |
| `inclusive` | `usque` | `حتى` | `inklusiv` | `incluyente` | `inclusif` | `तक` | `inclusivo` | `включая` | `จนถึง` | `tới` | `到` | `直到` |
| `interface` | `implendum` | `عقد` | `schnittstelle` | `interfaz` | `interface` | `अनुबन्ध` | `interface` | `интерфейс` | `สัญญา` | `giao_ước` | `契约` | `待實作介面` |
| `interleaved` | `interleaved` | `interleaved` | `verschränkt` | `intercalado` | `entrelacé` | `interleaved` | `intercalado` | `чередуемый` | `interleaved` | `interleaved` | `interleaved` | `interleaved` |
| `internal` | `interna` | `داخلي` | `intern` | `interno` | `interne` | `आंतरिक` | `interno` | `внутренний` | `ภายในองค์กร` | `nội_bộ` | `内部` | `內部` |
| `is` | `est` | `هو` | `ist` | `es` | `est` | `है` | `é` | `есть` | `เป็น` | `là` | `是` | `是` |
| `json` | `json` | `جسون` | `json` | `json` | `json` | `json` | `json` | `джейсон` | `json` | `json` | `json` | `JSON` |
| `kernel` | `nucleum` | `نواة` | `kern` | `núcleo` | `noyau` | `कर्नेल` | `núcleo` | `ядро` | `เคอร์เนล` | `hạt_nhân` | `内核` | `內核` |
| `lambda` | `clausura` | `إغلاق` | `lambda` | `clausura` | `lambda` | `समापन` | `lambda` | `лямбда` | `ปิดล้อม` | `đóng` | `闭包` | `閉包` |
| `lane` | `lane` | `مسار` | `spur` | `carril` | `voie` | `लेन` | `raia` | `полоса` | `เลน` | `làn` | `车道` | `車道` |
| `le` | `le` | `le` | `le` | `le` | `le` | `le` | `le` | `младший` | `le` | `le` | `小端` | `小端` |
| `let` | `sit` | `ليكن` | `sei` | `sea` | `soit` | `बैठा` | `seja` | `пусть` | `กำหนด` | `đặt` | `设` | `設為` |
| `line` | `lineam` | `سطرا` | `zeile` | `línea` | `ligne` | `पंक्ति` | `linha` | `строка` | `บรรทัด` | `dòng` | `行` | `行` |
| `long` | `longum` | `مفصل` | `lang` | `largo` | `long` | `विस्तृत` | `longo` | `длинный` | `ยาว` | `dài` | `详` | `詳` |
| `lower` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` |
| `main` | `incipit` | `بداية` | `start` | `inicio` | `principal` | `आरंभ` | `principal` | `начало` | `เริ่ม` | `bắt_đầu` | `入口` | `入口` |
| `map` | `mapa` | `ماثل` | `zuordnen` | `transformar` | `transformer` | `मैपो` | `transforme` | `отображение` | `แมป` | `chiếu` | `映照` | `映射` |
| `match` | `discerne` | `طابق` | `unterscheide` | `emparejar` | `selon` | `मिलाओ` | `combine` | `сопоставь` | `แยก` | `phân_tích` | `匹配` | `比對` |
| `max` | `maxima` | `الأقصى` | `max` | `máximo` | `max` | `अधिकतम` | `máx` | `макс` | `สูงสุด` | `lớn_nhất` | `最大` | `最大` |
| `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` |
| `min` | `minima` | `الأدنى` | `min` | `mínimo` | `min` | `न्यूनतम` | `mín` | `мин` | `ต่ำสุด` | `nhỏ_nhất` | `最小` | `最小` |
| `module` | `regio` | `وحدة` | `modul` | `módulo` | `module` | `क्षेत्र` | `módulo` | `модуль` | `โมดูล` | `vùng` | `模块` | `模組` |
| `mut` | `varia` | `قابل_للتغيير` | `änderbar` | `mutable` | `mutable` | `परिवर्तनीय` | `mutável` | `изменяемый` | `แก้ไขได้` | `khả_biến` | `可变` | `可變` |
| `mut` | `varia` | `قابل_للتغيير` | `änderbar` | `mutable` | `mutable` | `परिवर्तनीय` | `mutável` | `изменяемый` | `แก้ไขได้` | `khả_biến` | `可变` | `可變` |
| `name` | `nomen` | `اسم` | `name` | `nombre` | `nom` | `नाम` | `nome` | `имя` | `ชื่อ` | `tên` | `名称` | `名稱` |
| `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` |
| `not` | `non` | `ليس` | `nicht` | `no` | `non` | `नहीं` | `não` | `не` | `ไม่` | `không` | `非` | `非` |
| `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` |
| `null` | `nulla` | `غائب` | `null` | `nulo` | `nul` | `अभाव` | `nulo` | `нуль` | `ขาดหาย` | `vắng` | `缺失` | `缺失` |
| `oct` | `oct` | `ثماني` | `okt` | `oct` | `oct` | `oct` | `octal` | `восьмеричный` | `ฐานแปด` | `bát_phân` | `八进制` | `八進位` |
| `only` | `solum` | `فقط` | `nur` | `solo` | `seul` | `केवल` | `somente` | `только` | `เฉพาะ` | `chỉ` | `仅` | `僅限` |
| `only_in` | `solum_in` | `حصري` | `ausschließlich` | `únicamente` | `uniquement` | `केवलमें` | `unicamente` | `исключительно` | `เฉพาะใน` | `chỉ_trong` | `仅于` | `僅限於` |
| `operand` | `operandus` | `معامل` | `operand` | `operando` | `opérande` | `ऑपरेंड` | `operando` | `операнд` | `ตัวถูกดำเนินการ` | `toán_hạng` | `操作数` | `操作數` |
| `option` | `optio` | `خيار` | `option` | `opción` | `option` | `विकल्प` | `opção` | `опция` | `ตัวเลือก` | `tùy_chọn` | `选项` | `選項` |
| `optional` | `sponte` | `اختياري` | `optional` | `opcional` | `optionnel` | `स्वेच्छा` | `opcional` | `опциональный` | `สมัครใจ` | `tự_nguyện` | `可选` | `可選` |
| `options` | `optiones` | `خيارات` | `optionen` | `opciones` | `options` | `चयन` | `opções` | `параметры` | `ทางเลือก` | `lựa_chọn` | `可选项` | `可選項` |
| `or` | `aut` | `أو` | `oder` | `o` | `ou` | `या` | `ou` | `или` | `หรือ` | `hoặc` | `或` | `或` |
| `order` | `order` | `order` | `reihenfolge` | `orden` | `ordre` | `order` | `ordem` | `порядок` | `order` | `order` | `order` | `order` |
| `own` | `penes` | `ملك` | `eigen` | `poseer` | `acquérir` | `स्वामित्व` | `posse` | `владение` | `เป็นเจ้าของ` | `sở_hữu` | `拥有` | `擁有` |
| `page` | `pagina` | `صفحة` | `seite` | `página` | `page` | `पृष्ठ` | `página` | `страница` | `หน้า` | `trang` | `页` | `頁` |
| `panic` | `mori` | `انهر` | `panik` | `pánico` | `paniquer` | `मरोजाओ` | `pânico` | `паника` | `ตาย` | `chết` | `崩溃` | `崩潰` |
| `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` |
| `pass` | `tacet` | `صمت` | `leerlauf` | `pasar` | `passer` | `मौन` | `passe` | `бездействие` | `เงียบ` | `im_lặng` | `静默` | `靜默` |
| `per` | `pro` | `حسب` | `je` | `por` | `par` | `अनुसार` | `por` | `на` | `ตาม` | `theo` | `按` | `按` |
| `print` | `nota` | `اعرض` | `drucke` | `imprimir` | `afficher` | `दिखाओ` | `imprima` | `печатай` | `บันทึก` | `ghi_chú` | `显示` | `註記` |
| `private` | `privata` | `خاص` | `privat` | `privado` | `privé` | `निजी` | `privado` | `приватный` | `ส่วนตัว` | `riêng_tư` | `私有` | `私有` |
| `product` | `factum` | `حاصل_الضرب` | `produkt` | `producto` | `produit` | `गुणनफल` | `produto` | `произведение` | `ผลคูณ` | `tích` | `求积` | `求積` |
| `protected` | `protecta` | `محمي` | `geschützt` | `protegido` | `protégé` | `संरक्षित` | `protegido` | `защищенный` | `ป้องกัน` | `bảo_vệ` | `保护` | `保護` |
| `public` | `publica` | `عام` | `öffentlich` | `público` | `public` | `सार्वजनिक` | `público` | `публичный` | `สาธารณะ` | `công_khai` | `公开` | `公開` |
| `pure` | `purus` | `نقي` | `rein` | `puro` | `pur` | `शुद्ध` | `puro` | `чистый` | `บริสุทธิ์` | `thuần` | `纯` | `純` |
| `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `радикс` | `radix` | `radix` | `radix` | `radix` |
| `range` | `ab` | `نطاق` | `bereich` | `rango` | `plage` | `सीमा` | `faixa` | `диапазон` | `ช่วง` | `khoảng` | `范围` | `範圍` |
| `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` |
| `read` | `lege` | `اقرأ` | `lies` | `leer` | `lire` | `पढ़ो` | `leia` | `читай` | `อ่าน` | `đọc` | `读取` | `讀取` |
| `readonly` | `immutata` | `ثابتة` | `schreibgeschützt` | `inmutable` | `immuable` | `अपरिवर्तित` | `imutável` | `неизменяемый` | `ไม่เปลี่ยนแปลง` | `bất_biến` | `不变` | `不變` |
| `reduce` | `reducta` | `اختزل` | `reduziere` | `reducir` | `réduire` | `समेटो` | `reduza` | `свертка` | `ลดรูป` | `rút_gọn` | `归约` | `歸約` |
| `ref` | `de` | `عن` | `verweis` | `ref` | `réf` | `से` | `ref` | `ссылка` | `จาก` | `ra` | `借自` | `從` |
| `reject` | `reice` | `ارفض` | `ablehnen` | `rechazar` | `rejeter` | `अस्वीकार` | `rejeite` | `отклони` | `ปฏิเสธ` | `từ_chối` | `拒绝` | `拒絕` |
| `relaxed` | `laxus` | `مسترخ` | `gelockert` | `relajado` | `relâché` | `शिथिल` | `relaxado` | `ослабленный` | `ผ่อนปรน` | `nới_lỏng` | `宽松` | `寬鬆` |
| `rename` | `verte` | `إعادة_تسمية` | `umbenennen` | `renombrar` | `renommer` | `नाम_बदलें` | `renomeie` | `переименуй` | `เปลี่ยนชื่อ` | `đổi_tên` | `改名` | `改名` |
| `repeat` | `repete` | `معاد` | `wiederhole` | `repetir` | `répéter` | `पुनरावृत्ति` | `repita` | `повтори` | `ทำซ้ำ` | `lặp_lại` | `重复` | `重複` |
| `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` |
| `require` | `requirit` | `يتطلب` | `erfordert` | `requerir` | `exiger` | `आवश्यक` | `exija` | `требуй` | `ต้องการ` | `yêu_cầu` | `需求` | `需要` |
| `rest` | `ceteri` | `باقي` | `rest` | `resto` | `reste` | `बाकी` | `resto` | `остаток` | `ที่เหลือ` | `còn_lại` | `其余` | `其餘` |
| `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` |
| `return` | `redde` | `أعد` | `rückgabe` | `devolver` | `retourner` | `लौटाओ` | `retorne` | `верни` | `คืน` | `trả` | `返回` | `傳回` |
| `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` |
| `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` |
| `scan` | `scan` | `scan` | `scan` | `escanear` | `balayage` | `scan` | `varredura` | `скан` | `scan` | `scan` | `scan` | `scan` |
| `schema` | `schema` | `مخطط` | `schema` | `esquema` | `schéma` | `स्कीमा` | `esquema` | `схема` | `สคีมา` | `lược_đồ` | `架构` | `結構` |
| `self` | `ego` | `ذات` | `selbst` | `propio` | `soi` | `मैं` | `próprio` | `сам` | `ตัวฉัน` | `tôi` | `自身` | `自身` |
| `setup` | `praepara` | `جهز` | `aufbau` | `preparar` | `préparer` | `पूर्वतैयार` | `prepare` | `подготовка` | `เตรียม` | `chuẩn_bị` | `备置` | `準備` |
| `shared` | `commune` | `مشترك` | `geteilt` | `compartido` | `partagé` | `साझा` | `compartilhado` | `общий` | `ใช้ร่วม` | `dùng_chung` | `共享` | `共享` |
| `short` | `brevis` | `مختصر` | `kurz` | `corto` | `court` | `संक्षिप्त` | `curto` | `краткий` | `สั้น` | `ngắn` | `简` | `簡` |
| `signed` | `signatus` | `بإشارة` | `vorzeichenbehaftet` | `signado` | `signé` | `चिह्नित` | `sinalizado` | `знаковый` | `มีเครื่องหมาย` | `có_dấu` | `有符号` | `有號` |
| `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` |
| `size` | `magnitudo` | `حجم` | `größe` | `tamaño` | `taille` | `आकार` | `tamanho` | `размер` | `ขนาด` | `kích_thước` | `维度` | `尺寸` |
| `skip` | `omitte` | `أهمل` | `überspringe` | `omitir` | `ignorer` | `छोड़ो` | `pule` | `пропусти` | `ละเว้น` | `bỏ_qua` | `跳过` | `略過` |
| `sort` | `ordinata` | `رتب` | `sortiere` | `ordenar` | `trier` | `क्रमबद्ध_करो` | `ordene` | `сортировка` | `เรียง` | `sắp_xếp` | `排序` | `排序` |
| `spread` | `sparge` | `انشر` | `entpacke` | `expandir` | `étaler` | `फैलाओ` | `espalhe` | `раскрой` | `กระจาย` | `rải` | `展开` | `展開` |
| `static` | `generis` | `سكوني` | `statisch` | `estático` | `statique` | `स्थैतिक` | `estático` | `статический` | `สถิต` | `tĩnh` | `静态` | `靜態` |
| `step` | `per` | `كل` | `schritt` | `paso` | `pas` | `प्रति` | `passo` | `шаг` | `ต่อ` | `qua` | `步` | `每` |
| `stop` | `siste` | `توقف` | `stopp` | `detener` | `arrêter` | `रुकें` | `pare` | `стоп` | `ยุติ` | `ngừng` | `停止` | `停止` |
| `sum` | `summa` | `المجموع` | `summe` | `suma` | `somme` | `योग` | `soma` | `сумма` | `ผลรวม` | `tổng` | `求和` | `求和` |
| `switch` | `elige` | `اختر` | `wähle` | `elegir` | `choisir` | `चुनो` | `escolha` | `выбери` | `เลือก` | `chọn` | `选择` | `選擇` |
| `tag` | `tag` | `وسم` | `marke` | `etiqueta` | `étiquette` | `टैग` | `etiqueta` | `метка` | `แท็ก` | `nhãn` | `标签` | `標籤` |
| `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` |
| `teardown` | `postpara` | `لاحق` | `abbau` | `desmontar` | `nettoyer` | `पश्चतैयार` | `desmonte` | `очистка` | `หลังเตรียม` | `sau_chuẩn_bị` | `收尾` | `後置準備` |
| `test` | `proba` | `اختبر` | `test` | `prueba` | `test` | `परीक्षण` | `teste` | `тест` | `ทดสอบ` | `kiểm_thử` | `测试` | `測試` |
| `then` | `ergo` | `إذن` | `dann` | `entonces` | `alors` | `अतः` | `então` | `тогда` | `ดังนั้น` | `do_đó` | `则` | `則` |
| `thread` | `filum` | `خيط` | `strang` | `hilo` | `fil` | `धागा` | `fio` | `поток` | `เส้นใย` | `sợi` | `线程` | `執行緒` |
| `throw` | `iace` | `ارم` | `wirf` | `lanzar` | `lever` | `इधरफेंको` | `lance` | `брось` | `โยน` | `ném` | `抛错` | `拋出` |
| `throws` | `iacit` | `يرمي` | `wirft` | `lanza` | `lève` | `फेंकता` | `lança` | `бросает` | `โยนผล` | `ném_lỗi` | `可抛` | `可拋` |
| `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` |
| `timeout` | `temporis` | `زمني` | `zeitlimit` | `plazo` | `délai` | `समय` | `prazo` | `таймаут` | `เวลา` | `thời_gian` | `时限` | `時限` |
| `todo` | `futurum` | `مستقبلي` | `unerledigt` | `pendiente` | `prévu` | `लंबित` | `pendente` | `предстоит` | `ค้าง` | `việc_cần_làm` | `预期` | `預期` |
| `total` | `total` | `total` | `gesamt` | `total` | `total` | `total` | `total` | `итог` | `total` | `total` | `total` | `total` |
| `trap` | `capta` | `فخ` | `abfangen` | `atrapar` | `piéger` | `जाल` | `intercepte` | `перехвати` | `ดัก` | `bẫy` | `陷阱` | `陷阱` |
| `true` | `verum` | `صواب` | `wahr` | `verdadero` | `vrai` | `सत्य` | `verdadeiro` | `истина` | `จริง` | `đúng` | `真` | `真` |
| `trunc` | `trunc` | `اقتطع` | `abschneiden` | `truncar` | `troncature` | `काटो` | `truncado` | `усечение` | `ตัดทิ้ง` | `cắt_bỏ` | `截断` | `截斷` |
| `tuple` | `iuncta` | `توبل` | `tupel` | `tupla` | `tuple` | `टपल` | `tupla` | `кортеж` | `ทูเพิล` | `bộ` | `元组` | `元組` |
| `type` | `typus` | `نمط` | `typenalias` | `tipo` | `type` | `प्रकार` | `tipo` | `тип` | `ชนิดนามแฝง` | `kiểu_tên` | `类型` | `型別` |
| `union` | `discretio` | `تمايز` | `vereinigung` | `unión` | `union` | `विभेद` | `união` | `объединение` | `สหภาพแยก` | `hợp_nhất` | `判别` | `分支聯集` |
| `unsafe` | `intutus` | `غير_آمن` | `unsicher` | `inseguro` | `risqué` | `असुरक्षित` | `inseguro` | `небезопасный` | `ไม่ปลอดภัย` | `không_an_toàn` | `不安全` | `不安全` |
| `unsigned` | `insignatus` | `بلا_إشارة` | `vorzeichenlos` | `sin_signo` | `non_signé` | `अचिह्नित` | `sem_sinal` | `беззнаковый` | `ไม่มีเครื่องหมาย` | `không_dấu` | `无符号` | `無號` |
| `unstable` | `nondum` | `غير_مستقر` | `instabil` | `inestable` | `instable` | `अस्थिर` | `experimental` | `нестабильный` | `ไม่เสถียร` | `không_ổn_định` | `不稳定` | `不穩定` |
| `until` | `donec` | `إلى_أن` | `bis` | `hasta` | `jusque` | `तबतक` | `até` | `до` | `จนกว่า` | `đến_khi` | `直到` | `直至` |
| `upper` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` | `superior` |
| `variant` | `finge` | `أنشئ` | `variante` | `variante` | `variante` | `गढ़ो` | `variante` | `вариант` | `สร้าง` | `tạo` | `构造` | `虛構` |
| `version` | `versio` | `إصدار` | `version` | `versión` | `version` | `संस्करण` | `versão` | `версия` | `เวอร์ชัน` | `phiên_bản` | `版本` | `版本` |
| `via` | `via` | `عبر` | `über` | `vía` | `via` | `द्वारा` | `via` | `через` | `ผ่านทาง` | `thông_qua` | `经由` | `經由` |
| `visibility` | `visibilitas` | `الظهور` | `sichtbarkeit` | `visibilidad` | `visibilité` | `दृश्यता` | `visibilidade` | `видимость` | `การมองเห็น` | `hiển_thị` | `可见性` | `可見性` |
| `warn` | `mone` | `نبه` | `warne` | `advertir` | `avertir` | `चेताओ` | `alerte` | `предупреди` | `เตือน` | `cảnh_báo` | `警告` | `警告` |
| `while` | `dum` | `طالما` | `solange` | `mientras` | `pendant` | `जबतक` | `enquanto` | `пока` | `ขณะ` | `trong_khi` | `当` | `當` |
| `with` | `cum` | `مع` | `mit` | `con` | `avec` | `साथ` | `com` | `с` | `พร้อม` | `cùng` | `与` | `與` |
| `within` | `intra` | `ضمن` | `innerhalb` | `dentro` | `dans` | `भीतर` | `dentro` | `внутри` | `ภายใน` | `trong` | `内` | `內含` |
| `word` | `verbum` | `كلمة` | `wort` | `palabra` | `mot` | `शब्द` | `palavra` | `слово` | `คำ` | `từ_máy` | `词` | `詞` |
| `wrapping` | `modulus` | `حلقة` | `zyklisch` | `modular` | `modulaire` | `मॉड्यूल` | `modular` | `циклический` | `โมดูลัส` | `môđun` | `模数` | `模數` |
| `write` | `scribe` | `اكتب` | `schreibe` | `escribir` | `écrire` | `लिखो` | `escreva` | `пиши` | `เขียน` | `viết` | `写入` | `寫出` |
| `yield` | `cede` | `سلم` | `liefere` | `ceder` | `produire` | `आगेबढ़ो` | `ceda` | `уступи` | `ให้` | `nhường` | `让出` | `讓出` |

## Types

| English | Latin | ar | de | es | fr | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `any` | `quidlibet` | `مهما` | `beliebig` | `cualquiera` | `quelconque` | `कुछभी` | `qualquer` | `всякое` | `อะไรก็ได้` | `bất_kỳ` | `任意` | `任意值` |
| `ArithmeticFault` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmetikFehler` | `FalloAritmético` | `FauteArithmétique` | `ArithmeticaFault` | `FalhaAritmética` | `СбойАрифметики` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmeticaFault` |
| `ascii` | `ascii` | `أسكي` | `ascii` | `ascii` | `ascii` | `ascii` | `ascii` | `аски` | `ascii` | `ascii` | `窄字串` | `ascii` |
| `atomic` | `atomic` | `ذري` | `atomar` | `atómico` | `atomique` | `परमाणु` | `atômico` | `атомарный` | `อะตอมิก` | `nguyên_tử` | `原子` | `原子` |
| `bits` | `bits` | `بتات` | `bits` | `bits` | `bits` | `बिट` | `bits` | `биты` | `บิต` | `bit` | `位` | `位元` |
| `bool` | `bivalens` | `منطقي` | `boolesch` | `booleano` | `booléen` | `तार्किक` | `booleano` | `булево` | `ตรรกะ` | `logic` | `布尔` | `布林` |
| `census` | `census` | `تعداد` | `zählung` | `censo` | `recensement` | `गणना` | `censo` | `сводка` | `สำมะโน` | `điều_tra` | `普查` | `普查` |
| `channel` | `sermo` | `قناة` | `kanal` | `canal` | `canal` | `चैनल` | `canal` | `канал` | `ช่องทาง` | `kênh` | `通道` | `通道` |
| `char` | `littera` | `حرف` | `zeichen` | `carácter` | `caractère` | `अक्षर` | `caractere` | `символ` | `อักขระ` | `ký_tự` | `字符` | `字元` |
| `clamp` | `clampa` | `تثبيت_الحافة` | `begrenzt` | `acotado` | `borné` | `किनारा_स्थिर` | `limitado` | `ограничение` | `ตรึงขอบ` | `kẹp_biên` | `钳制` | `鉗制` |
| `complex` | `complexus` | `مركب` | `komplex` | `complejo` | `complexe` | `सम्मिश्र` | `complexo` | `комплексное` | `เชิงซ้อน` | `phức` | `复数` | `複數` |
| `ConversionFault` | `ConversioFault` | `ConversioFault` | `UmwandlungsFehler` | `FalloConversión` | `FauteConversion` | `ConversioFault` | `FalhaConversão` | `СбойПреобразования` | `ConversioFault` | `ConversioFault` | `ConversioFault` | `ConversioFault` |
| `decimal` | `decimalis` | `عشري` | `dezimal` | `decimal` | `décimal` | `दशमलव` | `decimal` | `десятичное` | `ทศนิยม` | `số_thập_phân` | `十进制` | `十進制` |
| `error` | `erratum` | `خلل` | `fehler` | `error` | `erreur` | `गलती` | `erro` | `ошибка` | `ความผิดพลาด` | `sai_lầm` | `错误` | `失誤` |
| `filter` | `filtrum` | `مرشح` | `filter` | `filtro` | `filtre` | `फ़िल्टर` | `filtro` | `фильтр` | `ตัวกรอง` | `bộ_lọc` | `过滤器` | `篩選器` |
| `float` | `fractus` | `كسر` | `gleitkomma` | `flotante` | `flottant` | `भिन्न` | `flutuante` | `вещественное` | `เศษ` | `thập_phân` | `小数` | `小數` |
| `frame` | `scrinium` | `إطار` | `rahmen` | `marco` | `trame` | `फ़्रेम` | `quadro` | `кадр` | `เฟรม` | `khung` | `帧` | `幀` |
| `IndexFault` | `IndexFault` | `IndexFault` | `IndexFehler` | `FalloÍndice` | `FauteIndice` | `IndexFault` | `FalhaÍndice` | `СбойИндекса` | `IndexFault` | `IndexFault` | `IndexFault` | `IndexFault` |
| `instant` | `instans` | `لحظة` | `zeitpunkt` | `instante` | `instant` | `क्षण` | `instante` | `момент` | `อินสแตนซ์` | `thời_điểm` | `时刻` | `執行個體` |
| `int` | `numerus` | `عدد` | `ganzzahl` | `entero` | `entier` | `संख्या` | `inteiro` | `целое` | `จํานวน` | `số` | `整数` | `整數` |
| `iterator` | `cursor_t` | `مؤشر` | `iterator` | `iterador` | `itérateur` | `कर्सर` | `iterador` | `итератор` | `ตัวชี้` | `bộ_lặp` | `游标` | `游標` |
| `json` | `json` | `جسون` | `json` | `json` | `json` | `json` | `json` | `джейсон` | `json` | `json` | `json` | `JSON` |
| `ledger` | `tabulae` | `دفتر` | `register` | `libro` | `registre` | `बही` | `razão` | `реестр` | `สมุดบัญชี` | `sổ_cái` | `账本` | `帳本` |
| `list` | `lista` | `قائمة` | `liste` | `lista` | `liste` | `सूची` | `lista` | `список` | `รายการ` | `danh_sách` | `列表` | `列表` |
| `map` | `tabula` | `جدول` | `zuordnung` | `mapa` | `table` | `तालिका` | `mapa` | `словарь` | `ตาราง` | `bảng` | `映射` | `表格` |
| `MapFault` | `MapFault` | `MapFault` | `ZuordnungsFehler` | `FalloMapa` | `FauteTable` | `MapFault` | `FalhaMapa` | `СбойСловаря` | `MapFault` | `MapFault` | `MapFault` | `MapFault` |
| `matrix` | `matrix` | `مصفوفة` | `matrix` | `matriz` | `matrice` | `आव्यूह` | `matriz` | `матрица` | `เมทริกซ์` | `ma_trận` | `矩阵` | `矩陣` |
| `never` | `numquam` | `أبدا` | `niemals` | `nunca` | `jamais` | `कभीनहीं` | `nunca` | `никогда` | `ไม่เคย` | `không_bao_giờ` | `永不` | `永不` |
| `none` | `nihil` | `لاشيء` | `nichts` | `nada` | `rien` | `कुछनहीं` | `nenhum` | `ничто` | `ไม่มี` | `hư_không` | `无` | `無` |
| `object` | `objectum` | `كائن` | `objekt` | `objeto` | `objet` | `वस्तु` | `objeto` | `объект` | `ออบเจ็กต์` | `đối_tượng` | `对象` | `物件` |
| `pages` | `paginae` | `صفحات` | `seiten` | `páginas` | `pages` | `पृष्ठ` | `páginas` | `страницы` | `หน้า` | `trang` | `页` | `頁` |
| `promise` | `promissum` | `وعد` | `versprechen` | `promesa` | `promesse` | `वादा` | `promessa` | `обещание` | `คำมั่น` | `lời_hứa` | `期约` | `承諾` |
| `queue` | `queue` | `طابور` | `warteschlange` | `cola` | `file` | `कतार` | `fila` | `очередь` | `คิว` | `hàng_đợi` | `队列` | `佇列` |
| `range` | `intervallum` | `فترة` | `intervall` | `intervalo` | `intervalle` | `अंतराल` | `intervalo` | `интервал` | `อันตรภาค` | `miền` | `区间` | `區間` |
| `RangeFault` | `RangeFault` | `RangeFault` | `BereichsFehler` | `FalloRango` | `FautePlage` | `RangeFault` | `FalhaIntervalo` | `СбойДиапазона` | `RangeFault` | `RangeFault` | `RangeFault` | `RangeFault` |
| `receive` | `tuus` | `استقبال` | `empfänger` | `recibir` | `réception` | `पाना` | `recepção` | `прием` | `รับ` | `nhận` | `接收` | `接收` |
| `record` | `ratio` | `سجل` | `datensatz` | `registro` | `enregistrement` | `अभिलेख` | `registro` | `запись` | `บันทึก` | `bản_ghi` | `记录` | `記錄` |
| `reflect` | `reflexa` | `انعكاس_الحافة` | `gespiegelt` | `reflejo` | `reflété` | `किनारा_परावर्तन` | `reflexão` | `отражение` | `สะท้อนขอบ` | `phản_xạ_biên` | `反射` | `反射` |
| `regex` | `regex` | `تعبير` | `regex` | `regex` | `regex` | `regex` | `regex` | `регвыр` | `regex` | `chính_quy` | `regex` | `正規表示式` |
| `saturating` | `saturatus` | `مشبع` | `sättigend` | `saturado` | `saturant` | `संतृप्त` | `saturante` | `насыщаемое` | `อิ่มตัว` | `bão_hòa` | `饱和` | `飽和` |
| `send` | `meus` | `إرسال` | `sender` | `enviar` | `envoi` | `भेजना` | `envio` | `отправка` | `ส่ง` | `gửi` | `发送` | `發送` |
| `series` | `series` | `سلسلة` | `reihe` | `serie` | `série` | `शृंखला` | `série` | `ряд` | `ซีรีส์` | `chuỗi` | `序列` | `序列` |
| `set` | `copia` | `مجموعة` | `menge` | `conjunto` | `ensemble` | `समुच्चय` | `conjunto` | `множество` | `ชุด` | `tập_hợp` | `集合` | `副本` |
| `signed` | `signatus` | `بإشارة` | `vorzeichenbehaftet` | `signado` | `signé` | `चिह्नित` | `sinalizado` | `знаковый` | `มีเครื่องหมาย` | `có_dấu` | `有符号` | `有號` |
| `sparse` | `sparsa` | `متفرقة` | `dünnbesetzt` | `disperso` | `creux` | `विरल` | `esparso` | `разреженное` | `กระจัดกระจาย` | `thưa` | `稀疏` | `稀疏` |
| `stack` | `stack` | `مكدس` | `stapel` | `pila` | `pile` | `स्टैक` | `pilha` | `стек` | `สแตก` | `ngăn_xếp` | `栈` | `堆疊` |
| `string` | `textus` | `نص` | `text` | `texto` | `chaîne` | `पाठ` | `texto` | `текст` | `ข้อความ` | `văn_bản` | `文本` | `文字` |
| `tensor` | `tensor` | `موتر` | `tensor` | `tensor` | `tenseur` | `टेंसर` | `tensor` | `тензор` | `เทนเซอร์` | `ten_xo` | `张量` | `張量` |
| `trapped` | `interceptum` | `محتجز` | `abgefangen` | `atrapado` | `piégé` | `फँसा` | `interceptado` | `перехваченное` | `ติดกับดัก` | `mắc_bẫy` | `被困` | `受困` |
| `trapping` | `exactus` | `دقيق` | `abfangend` | `exacto` | `strict` | `सटीक` | `exato` | `строгое` | `แม่นยำ` | `chính_xác` | `精确` | `精確` |
| `unknown` | `ignotum` | `مجهول` | `unbekannt` | `desconocido` | `inconnu` | `अज्ञात` | `desconhecido` | `неизвестное` | `ไม่รู้` | `chưa_biết` | `未知` | `未知` |
| `unsigned` | `insignatus` | `بلا_إشارة` | `vorzeichenlos` | `sin_signo` | `non_signé` | `अचिह्नित` | `sem_sinal` | `беззнаковый` | `ไม่มีเครื่องหมาย` | `không_dấu` | `无符号` | `無號` |
| `value` | `valor` | `قيمة` | `wert` | `valor` | `valeur` | `मान` | `valor` | `значение` | `ค่า` | `giá_trị` | `动态值` | `值` |
| `vector` | `vector` | `متجه` | `vektor` | `vector` | `vecteur` | `सदिश` | `vetor` | `вектор` | `เวกเตอร์` | `vectơ` | `向量` | `向量` |
| `void` | `vacuum` | `فراغ` | `leere` | `vacío` | `néant` | `रिक्त` | `vazio` | `пустота` | `เปล่า` | `trống` | `无值` | `空值` |
| `words` | `verba` | `كلمات` | `wörter` | `palabras` | `mots` | `शब्द` | `palavras` | `слова` | `คำ` | `từ_máy` | `词` | `詞` |
| `wrap` | `involuta` | `التفاف_الحافة` | `umlaufend` | `envuelto` | `cyclique` | `किनारा_लपेट` | `envoltório` | `обертка` | `วนขอบ` | `vòng_biên` | `环绕` | `環繞` |
| `wrapping_ty` | `modulus_t` | `نوع_حلقة` | `modultyp` | `cíclico` | `modulo` | `मॉड्यूल_टाइप` | `modular` | `модульное` | `ค่ามอดุลัส` | `môđun_kiểu` | `模数类型` | `模數类型` |

## Intrinsics

Latin has no `[intrinsics]` section, so the Latin column carries each intrinsic's canonical name, which is the Latin spelling. Two canonicals can share one English word — `unio` and `union` both read `union` — so read the Latin column to tell them apart.

| English | Latin | ar | de | es | fr | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` | `above` |
| `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` |
| `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` |
| `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` |
| `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` |
| `add` | `adde` | `أضف` | `addiere` | `añadir` | `ajouter` | `जोड़ो` | `adicione` | `добавь` | `เพิ่ม` | `thêm` | `添加` | `新增` |
| `added` | `addita` | `مضاف` | `addiert` | `añadido` | `ajouté` | `जोड़ा` | `somado` | `прибавленный` | `เพิ่มแล้ว` | `đã_thêm` | `已添加` | `已新增` |
| `added_bias` | `addita_bias` | `مضاف_الانحياز` | `biasaddiert` | `sesgado` | `biaisé` | `बायस_जोड़ा` | `enviesado` | `смещенный` | `เพิ่มไบแอส` | `đã_thêm_độ_lệch` | `加偏置` | `加偏置` |
| `all` | `omnia` | `الكل` | `alle` | `todos` | `tous` | `सभी` | `todos` | `все` | `ทั้งหมด` | `tất_cả` | `全部` | `全部` |
| `any` | `quilibet` | `أي` | `irgendein` | `alguno` | `existe` | `कोई` | `algum` | `любой` | `ใดก็ได้` | `bất_kỳ` | `任一` | `任一` |
| `append` | `appende` | `ألحق` | `anhängen` | `agregar` | `annexer` | `पीछे_जोड़ो` | `anexe` | `допиши` | `ต่อท้าย` | `nối_đuôi` | `追加` | `附加` |
| `apply` | `applica` | `طبق` | `anwenden` | `aplicar` | `appliquer` | `लगाओ` | `aplique` | `примени` | `ประยุกต์` | `áp_dụng` | `应用` | `套用` |
| `approx` | `approximata` | `مقارب` | `ungefähr` | `aproximado` | `approché` | `सन्निकट` | `aproximado` | `приближенно` | `ประมาณ` | `xấp_xỉ` | `近似` | `近似` |
| `argmax` | `argmaxima` | `فهرس_الأكبر` | `argmax` | `argmáx` | `argmax` | `argmax` | `argmáx` | `аргмакс` | `ดัชนีค่าสูงสุด` | `argmax` | `最大值索引` | `最大值索引` |
| `argmin` | `argminima` | `فهرس_الأصغر` | `argmin` | `argmín` | `argmin` | `argmin` | `argmín` | `аргмин` | `ดัชนีค่าต่ําสุด` | `argmin` | `最小值索引` | `最小值索引` |
| `argsort` | `argsort` |  |  |  |  |  |  |  |  |  |  |  |
| `ascii` | `ascii` | `آسكي` | `asciizeichen` | `esascii` | `estascii` | `अस्की` | `éascii` | `аски` | `แอสกี` | `mãascii` | `阿斯基` | `阿斯基` |
| `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` |
| `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` |
| `at` | `apud` | `عند` | `bei` | `en` | `à` | `पर` | `em` | `элемент` | `ที่` | `tại` | `在` | `在` |
| `at_least` | `maxime` | `على_الأقل` | `mindestens` | `al_menos` | `minorer` | `कम_से_कम` | `pelo_menos` | `не_менее` | `อย่างน้อย` | `ít_nhất` | `至少` | `至少` |
| `at_most` | `minime` | `على_الأكثر` | `höchstens` | `como_máximo` | `majorer` | `अधिक_से_अधिक` | `no_máximo` | `не_более` | `อย่างมาก` | `nhiều_nhất` | `至多` | `至多` |
| `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` |
| `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` |
| `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` |
| `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` |
| `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` | `below` |
| `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` |
| `bisect` | `biseca` | `اقسم_نصفين` | `halbiere` | `bisecar` | `bissecter` | `द्विभाजित` | `bissectar` | `разделить_пополам` | `แบ่งครึ่ง` | `chia_đôi` | `二分` | `二分` |
| `bit_and` | `coniuncta` | `و_بت` | `bitund` | `conjunción` | `conjoint` | `बिट_और` | `conjunção` | `конъюнкция` | `และบิต` | `và_bit` | `按位与` | `位元與` |
| `bit_and_assign` | `coniunge` | `و_بت_إسناد` | `bitundsetze` | `conjuntar` | `conjoindre` | `बिट_और_सौंपो` | `conjunte` | `маскируй` | `และบิตกําหนด` | `và_bit_gán` | `按位与赋值` | `位元與指派` |
| `bit_or` | `disiuncta` | `أو_بت` | `bitoder` | `disyunción` | `disjoint` | `बिट_या` | `disjunção` | `дизъюнкция` | `หรือบิต` | `hoặc_bit` | `按位或` | `位元或` |
| `bit_or_assign` | `disiunge` | `أو_بت_إسناد` | `bitodersetze` | `disyuntar` | `disjoindre` | `बिट_या_सौंपो` | `disjunte` | `объедини` | `หรือบิตกําหนด` | `hoặc_bit_gán` | `按位或赋值` | `位元或指派` |
| `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` |
| `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` |
| `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` |
| `compare_exchange` | `compare_exchange` | `قارن_وبدل` | `vergleichstausch` | `comparar_intercambiar` | `comparer_échanger` | `तुलना_और_बदलो` | `compare_troque` | `сравни_обменяй` | `เทียบแล้วสลับ` | `so_sánh_và_đổi` | `比较并交换` | `比較並交換` |
| `complement` | `complementa` | `كمل` | `komplementiere` | `complementar` | `complémenter` | `पूरक_करो` | `complemente` | `инвертируй` | `กลับบิต` | `bù` | `取补` | `取補` |
| `complemented` | `complementata` | `مكمل` | `komplementiert` | `complementado` | `complémenté` | `पूरक` | `complementado` | `инвертированный` | `กลับบิตแล้ว` | `đã_bù` | `已取补` | `已取補` |
| `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` |
| `contains` | `continet` | `يحتوي` | `enthält` | `contiene` | `contient` | `शामिल` | `contém` | `содержит` | `ประกอบด้วย` | `chứa` | `包含` | `包含` |
| `control` | `control` | `تحكم` | `steuerzeichen` | `escontrol` | `contrôle` | `नियंत्रण` | `controle` | `управляющий` | `ควบคุม` | `điềukhiển` | `控制` | `控制` |
| `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` |
| `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` |
| `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` |
| `create` | `crea` | `أنشئ` | `erstelle` | `crear` | `créer` | `बनाओ` | `crie` | `создай` | `สร้าง` | `tạo` | `创建` | `建立` |
| `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` |
| `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` |
| `cumulate` | `cumulata` | `تراكمي` | `kumuliere` | `acumular` | `cumulé` | `संचयी` | `acumule` | `накопленный` | `สะสม` | `tích_lũy` | `累积` | `累積` |
| `delete` | `dele` | `امسح` | `lösche` | `eliminar` | `supprimer` | `मिटाओ` | `remova` | `удали` | `ลบ` | `xóa` | `删除` | `刪除` |
| `densify` | `densata` | `كثف` | `verdichte` | `densificar` | `densifier` | `घना_करो` | `densifique` | `уплотни` | `ทําให้หนาแน่น` | `làm_đặc` | `稠密化` | `稠密化` |
| `difference` | `differentia` | `الفرق` | `differenz` | `diferencia` | `différence` | `अंतर` | `diferença` | `разность` | `ผลต่าง` | `hiệu` | `差集` | `差集` |
| `difference_symmetric` | `symmetrica` | `الفرق_المتماثل` | `symdifferenz` | `simétrica` | `symétrique` | `सममित_अंतर` | `simétrica` | `симметричная` | `ผลต่างสมมาตร` | `hiệu_đối_xứng` | `对称差集` | `對稱差集` |
| `digit` | `digit` | `رقم` | `ziffer` | `esdígito` | `chiffre` | `अंक` | `dígito` | `цифра` | `เลข` | `chữsố` | `数字` | `數字` |
| `divide` | `divida` | `اقسم` | `dividiere` | `dividir` | `diviser` | `भाग_दो` | `dividir` | `раздели` | `หาร` | `chia` | `除以` | `除以` |
| `divided` | `divisa` | `مقسوم` | `dividiert` | `dividido` | `divisé` | `विभाजित` | `dividido` | `деленный` | `หารแล้ว` | `đã_chia` | `已除以` | `已除以` |
| `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` |
| `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` |
| `drain` | `exhauri` | `استنزف` | `leere` | `vaciar` | `vider` | `खाली_करो` | `drene` | `исчерпай` | `ระบาย` | `xả_hết` | `耗尽` | `耗盡` |
| `drop` | `omissa` | `أسقط` | `verwerfe` | `omitir` | `omettre` | `आरंभ_छोड़ो` | `descarte` | `отбрось` | `ข้าม` | `bỏ_qua` | `丢弃` | `捨棄` |
| `edge` | `limes` | `حافة` | `kante` | `borde` | `bord` | `किनारा` | `borda` | `граница` | `ขอบ` | `biên` | `边界` | `邊界` |
| `end` | `terminus` | `النهاية` | `ende` | `fin` | `fin` | `अंत` | `fim` | `конец` | `สิ้นสุด` | `kết_thúc` | `结束` | `結束` |
| `ends_with` | `finis` | `ينتهي_ب` | `endetmit` | `termina` | `finit` | `पर_समाप्त` | `termina` | `кончается` | `ลงท้ายด้วย` | `kết_thúc_bằng` | `结尾是` | `結尾是` |
| `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` |
| `escape` | `munita` | `تهريب` | `maskiere` | `escapar` | `échapper` | `एस्केप` | `escape` | `экранируй` | `เอสเคป` | `thoát_ký_tự` | `转义` | `跳脫` |
| `exchange` | `exchange` | `بدل` | `tausche` | `intercambiar` | `échanger` | `अदलाबदली` | `troque` | `обменяй` | `สลับ` | `đổi` | `交换` | `交換` |
| `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` |
| `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` |
| `expanded` | `expande` | `وسع` | `erweitert` | `expandido` | `étendu` | `फैलाओ` | `expandido` | `расширенный` | `ขยายมุมมอง` | `mở_rộng` | `扩展` | `擴展` |
| `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` |
| `extend` | `extende` | `ألحق_الكل` | `erweitere` | `extender` | `étendre` | `पीछे_मिलाओ` | `estenda` | `расширь` | `ขยาย` | `nối_dài` | `扩展` | `擴展` |
| `fill` | `reple` | `املأ` | `fülle` | `llenar` | `remplir` | `भरो` | `preencha` | `заполни` | `เติม` | `điền` | `填充` | `填充` |
| `filter` | `filtrata` | `رشح` | `filtere` | `filtrar` | `filtrer` | `छानो` | `filtre` | `фильтруй` | `กรอง` | `lọc` | `过滤` | `過濾` |
| `find` | `inventa` | `ابحث` | `finde` | `encontrar` | `trouver` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `find` | `reperi` | `ابحث` | `finde` | `encontrar` | `trouver` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `find` | `reperta` | `ابحث` | `finde` | `encontrar` | `trouver` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `find_all` | `collecta` | `ابحث_عن_الكل` | `findealle` | `recolectar` | `collecter` | `सभी_खोज` | `colete` | `собери` | `ค้นหาทั้งหมด` | `tìm_tất_cả` | `查找全部` | `尋找全部` |
| `finish` | `fini` | `أنهي` | `beende` | `finalizar` | `terminer` | `समाप्त_करो` | `finalize` | `заверши` | `จบ` | `kết_thúc` | `结束` | `結束` |
| `finite` | `finite` | `محدود` | `endlich` | `finito` | `fini` | `परिमित` | `finito` | `конечное` | `จํากัด` | `huuhan` | `有限` | `有限` |
| `first` | `primus` | `الأول` | `erstes` | `primero` | `premier` | `पहला` | `primeiro` | `первый` | `ตัวแรก` | `đầu_tiên` | `第一个` | `第一個` |
| `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` |
| `flip` | `alterna` | `اقلب` | `kippe` | `voltear` | `basculer` | `पलटो` | `alterne` | `переключи` | `พลิกค่า` | `lật` | `翻转` | `翻轉` |
| `flipped` | `alternata` | `مقلوب` | `gekippt` | `volteado` | `basculé` | `पलटा` | `alternado` | `переключенный` | `พลิกแล้ว` | `đã_lật` | `已翻转` | `已翻轉` |
| `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` |
| `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` |
| `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` |
| `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` |
| `get` | `accipe` | `اجلب` | `hole` | `obtener` | `obtenir` | `पाओ` | `obtenha` | `получи` | `ดึง` | `lấy` | `获取` | `取得` |
| `greater` | `maior` | `أكبر` | `größer` | `mayor` | `supérieur` | `बड़ा` | `superior` | `больше` | `มากกว่า` | `lớn_hơn` | `大于` | `大於` |
| `group` | `coetus` | `مجموعة` | `gruppe` | `agrupar` | `groupe` | `समूह` | `grupo` | `группа` | `กลุ่ม` | `nhóm` | `分组` | `分組` |
| `has` | `habet` | `يملك` | `hat` | `tiene` | `possède` | `उपस्थित` | `possui` | `имеет` | `มีอยู่` | `có` | `含有` | `含有` |
| `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` |
| `infinite` | `infinite` | `لانهائي` | `unendlich` | `infinito` | `infini` | `अनंत` | `infinito` | `бесконечное` | `อนันต์` | `vohan` | `无穷` | `無窮` |
| `insert` | `insere` | `أدرج` | `einschieben` | `insertar` | `insérer` | `जोड़ें` | `inserir` | `вставить` | `แทรก` | `chèn` | `插入` | `插入` |
| `intersect` | `inter` | `تقاطع` | `schneide` | `intersecar` | `croiser` | `प्रतिच्छेद` | `interseccione` | `пересеки` | `ตัดกัน` | `giao_với` | `相交` | `相交` |
| `intersection` | `intersectio` | `التقاطع` | `schnittmenge` | `intersección` | `intersection` | `प्रतिच्छेदन` | `interseção` | `пересечение` | `ส่วนตัด` | `giao` | `交集` | `交集` |
| `invert` | `inversa` | `معكوس` | `invertiert` | `inverso` | `inversé` | `व्युत्क्रम` | `invertido` | `обратный` | `ผกผัน` | `nghịch_đảo` | `求逆` | `求逆` |
| `is_empty` | `vacua` | `فارغ` | `istleer` | `vacío` | `vide` | `रिक्त` | `vazio` | `пусто` | `ว่าง` | `rỗng` | `为空` | `為空` |
| `iterator` | `cursor` | `مؤشر` | `iterator` | `iterador` | `itérateur` | `कर्सर` | `iterador` | `итератор` | `ตัวชี้` | `bộ_lặp` | `游标` | `游標` |
| `join` | `conglutina` | `اضمم` | `verbinde` | `une` | `joins` | `एकसाथ_जोड़ो` | `junte` | `соедини` | `เชื่อม` | `nối` | `连接` | `連接` |
| `keys` | `claves` | `المفاتيح` | `schlüssel` | `llaves` | `clés` | `कुंजियाँ` | `chaves` | `ключи` | `คีย์` | `khóa` | `键列表` | `鍵列表` |
| `last` | `ultimus` | `الأخير` | `letztes` | `último` | `dernier` | `अंतिम` | `último` | `последний` | `ตัวสุดท้าย` | `cuối_cùng` | `最后一个` | `最後一個` |
| `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` |
| `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` |
| `length` | `longitudo` | `طول` | `länge` | `longitud` | `longueur` | `लंबाई` | `comprimento` | `длина` | `ความยาว` | `độ_dài` | `长度` | `長度` |
| `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` |
| `less` | `minor` | `أصغر` | `kleiner` | `menor` | `inférieur` | `छोटा` | `inferior` | `меньше` | `น้อยกว่า` | `nhỏ_hơn` | `小于` | `小於` |
| `letter` | `letter` | `حرف` | `buchstabe` | `esletra` | `lettre` | `अक्षर` | `letra` | `буква` | `อักษร` | `chữcái` | `字母` | `字母` |
| `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` |
| `load` | `load` | `حمل` | `lade` | `cargar` | `charger` | `लोड` | `carregue` | `загрузи` | `โหลด` | `nạp` | `加载` | `載入` |
| `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` |
| `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` |
| `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` |
| `lower` | `lower` | `سفلى` | `kleinbuchstabe` | `esminúscula` | `minuscule` | `छोटा` | `minúsculo` | `строчная` | `พิมพ์เล็ก` | `viếtthường` | `小写` | `小寫` |
| `lowercase` | `minuscula` | `أحرف_صغيرة` | `kleinschrift` | `minúsculas` | `minuscules` | `छोटे_अक्षर` | `minúsculas` | `строчные` | `ตัวพิมพ์เล็ก` | `chữ_thường` | `小写` | `小寫` |
| `map` | `mappata` | `حول` | `abbilden` | `mapear` | `mapper` | `रूपांतरित` | `mapeie` | `отобрази` | `แปลง` | `ánh_xạ` | `变换` | `變換` |
| `matches` | `consentit` | `يطابق` | `passt` | `coincide` | `correspond` | `मेल_खाता_है` | `corresponde` | `совпадает` | `ตรงกับ` | `khớp` | `匹配` | `比對` |
| `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` |
| `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` |
| `max` | `maxima` | `قيمة_العظمى` | `max` | `máximo` | `max` | `अधिकतम_अक्ष` | `máx` | `макс` | `ค่าสูงสุด_แกน` | `lớn_nhất_theo_trục` | `最大轴` | `最大軸` |
| `maximum` | `maximus` | `الأقصى` | `maximum` | `máxima` | `maximum` | `अधिकतम` | `máximo` | `максимум` | `สูงสุด` | `lớn_nhất` | `最大值` | `最大值` |
| `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` |
| `min` | `minima` | `قيمة_الصغرى` | `min` | `mínimo` | `min` | `न्यूनतम_अक्ष` | `mín` | `мин` | `ค่าต่ําสุด_แกน` | `nhỏ_nhất_theo_trục` | `最小轴` | `最小軸` |
| `minimum` | `minimus` | `الأدنى` | `minimum` | `mínima` | `minimum` | `न्यूनतम` | `mínimo` | `минимум` | `ต่ําสุด` | `nhỏ_nhất` | `最小值` | `最小值` |
| `modulo` | `modulata` | `الباقي` | `modulo` | `módulo` | `modulo` | `शेषफल` | `módulo` | `остаток` | `มอดูโล` | `chia_lấy_dư` | `取模` | `取餘` |
| `modulo_assign` | `modula` | `أسند_الباقي` | `modulosetze` | `modular` | `moduler` | `शेषफल_सौंपो` | `module` | `модулируй` | `มอดูโลกําหนด` | `chia_lấy_dư_gán` | `取模赋值` | `取餘指派` |
| `multiplied` | `multiplicata` | `مضروب` | `multipliziert` | `multiplicado` | `multiplié` | `गुणित` | `multiplicado` | `умноженный` | `คูณแล้ว` | `đã_nhân` | `已乘以` | `已乘以` |
| `multiply` | `multiplica` | `اضرب` | `multipliziere` | `multiplicar` | `multiplier` | `गुणा_करो` | `multiplicar` | `умножь` | `คูณ` | `nhân` | `乘以` | `乘以` |
| `named` | `nominatus` | `مسماة` | `benannt` | `nombrado` | `nommé` | `नामित` | `nomeado` | `именованная` | `กลุ่มชื่อ` | `đặt_tên` | `命名分组` | `命名分組` |
| `nan` | `nan` | `nan` | `nan` | `nan` | `nan` | `nan` | `nan` | `нечисло` | `nan` | `nan` | `nan` | `nan` |
| `negate` | `nega` | `اعكس_الإشارة` | `negiere` | `negar` | `opposer` | `चिह्न_पलटो` | `negue` | `отрицай` | `กลับเครื่องหมาย` | `đổi_dấu` | `取负` | `取負` |
| `negated` | `negativa` | `معكوس_الإشارة` | `negiert` | `negado` | `opposé` | `चिह्न_पलटा` | `negado` | `отрицательный` | `กลับเครื่องหมายแล้ว` | `đã_đổi_dấu` | `已取负` | `已取負` |
| `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` |
| `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` |
| `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` |
| `position` | `positio` | `موضع` | `position` | `posición` | `position` | `स्थान` | `posição` | `позиция` | `ตําแหน่ง` | `vị_trí` | `位置` | `位置` |
| `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` | `power` |
| `put` | `pone` | `ضع` | `einfügen` | `poner` | `placer` | `रखो` | `insira` | `положи` | `ใส่` | `đặt` | `放入` | `放入` |
| `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` |
| `reduce` | `reducta` | `اختزل` | `reduziere` | `reducir` | `réduire` | `समेटो` | `reduza` | `свертка` | `ลดรูป` | `rút_gọn` | `归约` | `歸約` |
| `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` |
| `remove_first` | `decapita` | `احذف_الأول` | `entferneerstes` | `desencolar` | `défiler` | `पहला_हटाओ` | `desenfileire` | `отсеки` | `ลบตัวแรก` | `bỏ_đầu` | `移除首项` | `移除首項` |
| `remove_last` | `detrahe` | `احذف_الأخير` | `entferneletztes` | `extraer` | `dépiler` | `अंतिम_हटाओ` | `desempilhe` | `извлеки` | `ลบตัวท้าย` | `bỏ_cuối` | `移除末项` | `移除末項` |
| `replace` | `muta` | `استبدل` | `ersetze` | `reemplazar` | `remplacer` | `बदलो` | `substitua` | `замени` | `แทนที่` | `thay` | `替换` | `替換` |
| `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` |
| `reverse` | `inverte` | `اعكس` | `umkehren` | `invertir` | `inverser` | `उलटो` | `inverta` | `переверни` | `กลับลําดับ` | `đảo` | `反转` | `反轉` |
| `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` |
| `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` |
| `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` | `round` |
| `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` |
| `scatter` | `scatter` | `بعثر` | `verteile` | `dispersar` | `disperser` | `बिखेरें` | `disperse` | `рассей` | `กระจาย` | `phân_tán` | `散布` | `散佈` |
| `set` | `ponde` | `اضبط` | `setze` | `fijar` | `affecter` | `निर्धारित_करो` | `defina` | `установи` | `กําหนด` | `thiết_lập` | `设置` | `設定` |
| `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` |
| `shift` | `disloco` | `أزح` | `verschiebe` | `desplazar` | `décaler` | `खिसकाओ` | `desloque` | `сдвиг` | `เลื่อน` | `dịch` | `平移` | `平移` |
| `shift_left` | `sinistra` | `أزح_يسارا` | `linksschiebe` | `desplazar_izq` | `décaler_gauche` | `बाएँ_सरकाओ` | `desloque_esq` | `сдвинь_влево` | `เลื่อนซ้าย` | `dịch_trái` | `左移` | `左移` |
| `shift_right` | `dextra` | `أزح_يمينا` | `rechtsschiebe` | `desplazar_der` | `décaler_droite` | `दाएँ_सरकाओ` | `desloque_dir` | `сдвинь_вправо` | `เลื่อนขวา` | `dịch_phải` | `右移` | `右移` |
| `shifted_left` | `sinistrata` | `مزاح_يسارا` | `linksgeschoben` | `desplazado_izq` | `décalé_gauche` | `बाएँ_सरकाया` | `deslocado_esq` | `сдвинут_влево` | `เลื่อนซ้ายแล้ว` | `đã_dịch_trái` | `已左移` | `已左移` |
| `shifted_right` | `dextrata` | `مزاح_يمينا` | `rechtsgeschoben` | `desplazado_der` | `décalé_droite` | `दाएँ_सरकाया` | `deslocado_dir` | `сдвинут_вправо` | `เลื่อนขวาแล้ว` | `đã_dịch_phải` | `已右移` | `已右移` |
| `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` |
| `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` |
| `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` |
| `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` |
| `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` |
| `sink` | `immerge` | `اغمر` | `senke` | `volcar` | `verser` | `डुबो` | `deposite` | `влей` | `จม` | `chìm` | `浸入` | `浸入` |
| `slice` | `sectio` | `شريحة` | `ausschnitt` | `rebanada` | `tranche` | `टुकड़ा` | `fatie` | `срез` | `ตัดช่วง` | `cắt` | `切片` | `切片` |
| `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` |
| `sort` | `ordina` | `رتب` | `sortiere` | `ordenar` | `trier` | `क्रमबद्ध_करो` | `ordene` | `сортируй` | `เรียง` | `sắp_xếp` | `排序` | `排序` |
| `sorted` | `ordinata` | `مرتب` | `sortiert` | `ordenado` | `trié` | `क्रमबद्ध` | `ordenado` | `отсортированный` | `เรียงแล้ว` | `đã_sắp_xếp` | `已排序` | `已排序` |
| `space` | `space` | `مسافة` | `leerzeichen` | `esespacio` | `espace` | `रिक्ति` | `espaço` | `пробел` | `ช่องว่าง` | `khoảngtrắng` | `空白` | `空白` |
| `split` | `divide` | `افصل` | `teile` | `partir` | `découper` | `बाँटो` | `separe` | `разбей` | `แยก` | `tách` | `分割` | `分割` |
| `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` |
| `start` | `principium` | `البداية` | `anfang` | `inicio` | `début` | `आरंभ` | `início` | `начало` | `เริ่มต้น` | `bắt_đầu` | `起始` | `起始` |
| `starts_with` | `initium` | `يبدأ_ب` | `beginntmit` | `comienza` | `commence` | `से_आरंभ` | `começa` | `начинается` | `ขึ้นต้นด้วย` | `bắt_đầu_bằng` | `开头是` | `開頭是` |
| `store` | `store` | `خزن` | `speichere` | `guardar` | `stocker` | `संचय` | `armazene` | `сохрани` | `เก็บ` | `lưu` | `存储` | `儲存` |
| `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` |
| `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` |
| `subtract` | `subtrahe` | `اطرح` | `subtrahiere` | `restar` | `soustraire` | `घटाओ` | `subtraia` | `вычти` | `ลบออก` | `trừ` | `减去` | `減去` |
| `subtracted` | `subtracta` | `مطروح` | `subtrahiert` | `restado` | `soustrait` | `घटाया` | `subtraído` | `вычтенный` | `ลบออกแล้ว` | `đã_trừ` | `已减去` | `已減去` |
| `sum` | `summa` | `المجموع` | `summe` | `suma` | `somme` | `योग` | `soma` | `сумма` | `ผลรวม` | `tổng` | `求和` | `求和` |
| `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` |
| `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` |
| `swap` | `commuta` | `بدّل` | `tauschen` | `permutar` | `permuter` | `बदलें` | `trocar` | `поменять` | `สับเปลี่ยน` | `hoánđổi` | `对调` | `對調` |
| `swizzle` | `swizzle` | `swizzle` | `swizzle` | `swizzle` | `swizzle` | `swizzle` | `swizzle` | `перестановка` | `swizzle` | `swizzle` | `swizzle` | `swizzle` |
| `take` | `prima` | `خذ_الأولى` | `nimm` | `tomar` | `prendre` | `पहले_लो` | `tome` | `возьми` | `ส่วนต้น` | `lấy_đầu` | `取前` | `取前` |
| `take_last` | `ultima` | `خذ_الأخيرة` | `nimmletzte` | `últimos` | `derniers` | `अंतिम_लो` | `últimos` | `последние` | `เอาท้าย` | `lấy_cuối` | `取后` | `取後` |
| `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` |
| `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` |
| `text` | `inventum` | `النص` | `treffer` | `texto` | `texte` | `पाठ` | `trecho` | `текст` | `ข้อความ` | `văn_bản` | `文本` | `文字` |
| `topk` | `topk` |  |  |  |  |  |  |  |  |  |  |  |
| `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` |
| `trim` | `recide` | `شذب` | `kürze` | `recortar` | `rogner` | `छाँटो` | `apare` | `обрежь` | `ตัดช่องว่าง` | `cắt_khoảng_trắng` | `修剪空白` | `修剪空白` |
| `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` |
| `union` | `unio` | `الاتحاد` | `vereinigung` | `unión` | `réunion` | `सम्मिलन` | `união` | `объединение` | `ส่วนรวม` | `hợp` | `并集` | `聯集` |
| `union` | `union` | `اتحاد` | `vereinigung` | `unión` | `réunion` | `सम्मिलन` | `união` | `объединение` | `ส่วนรวม` | `hợp` | `并集` | `聯集` |
| `upper` | `upper` | `عليا` | `großbuchstabe` | `esmayúscula` | `majuscule` | `बड़ा` | `maiúsculo` | `заглавная` | `พิมพ์ใหญ่` | `viếthoa` | `大写` | `大寫` |
| `uppercase` | `maiuscula` | `أحرف_كبيرة` | `großschrift` | `mayúsculas` | `majuscules` | `बड़े_अक्षर` | `maiúsculas` | `прописные` | `ตัวพิมพ์ใหญ่` | `chữ_hoa` | `大写` | `大寫` |
| `values` | `valores` | `القيم` | `werte` | `elementos` | `valeurs` | `मान` | `elementos` | `значения` | `ค่าทั้งหมด` | `giá_trị` | `值列表` | `值列表` |
| `view` | `formata` | `عرض_نوعي` | `ansicht` | `vista` | `vue` | `प्रकार_दृश्य` | `vista` | `вид` | `มุมมองชนิด` | `khung_nhìn_kiểu` | `类型视图` | `型別檢視` |

## Contested rows

4 rows are not declared by every pack. Each is owned by the compiler-side pack fix rather than by this table, which shows them as they are.

- `conversion` in `keywords`: missing from `en`, `la`.
- `responsum` in `keywords`: missing from `la`.
- `argsort` in `intrinsics`: missing from `ar`, `de`, `es`, `fr`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`.
- `topk` in `intrinsics`: missing from `ar`, `de`, `es`, `fr`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`.

Fetch list: https://faberlang.org/agents/index.md
