# Locales

One source file uses one locale pack. The files in this canon are English.
Keywords, types, and intrinsic names in a file come from that pack.

```faber locale=en
import from "faber:console"

# English source.
main {
    console.out ⇇ "en\n"
}
```

Do not write `//` (rejected as `E0082`). A `#` comment may stand on its own
line or trail a complete statement or opening `{`; putting `#` inside an
unfinished expression is rejected as `E0085`.

These tables show the 14 installed locale packs in Faber 1.45.0. Each row is
keyed by the compiler's canonical identity, which is distinct from the Latin
pack's spelling. Read across a row to compare declared spellings. A blank cell
means the pack does not declare that identity in that section; it does not by
itself describe runtime fallback or whether a spelling is accepted in context.
The same spelling can occur on multiple rows with distinct identities.

## Keywords

| Identity | English | Latin | ar | de | es | fr | he | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` | `air` |
| `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` | `alias` |
| `omnia` | `all` | `omnia` | `الكل` | `alle` | `todos` | `tous` | `הכל` | `सभी` | `todos` | `все` | `ทั้งหมด` | `tất_cả` | `全部` | `全部` |
| `permitte` | `allow` | `permitte` | `اسمح` | `erlaube` | `permitir` | `autoriser` | `אפשר` | `अनुमति` | `permita` | `разреши` | `อนุญาต` | `cho_phép` | `允许` | `允許` |
| `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` | `allowed` |
| `et` | `and` | `et` | `و` | `und` | `y` | `et` | `וגם` | `और` | `e` | `и` | `และ` | `và` | `且` | `且` |
| `annotatio` | `annotation` | `annotatio` | `تعليق_توضيحي` | `anmerkung` | `anotación` | `annotation` | `הערה` | `टीका` | `anotação` | `аннотация` | `คำอธิบายประกอบ` | `chú_thích` | `注解` | `註解` |
| `responsum` | `answer` | `responsum` | `أجب` | `antwort` | `responder` | `répondre` | `ענה` | `उत्तर` | `responda` | `ответ` | `ตอบ` | `trả_lời` | `应答` | `應答` |
| `quilibet` | `any` | `quilibet` | `أي` | `irgendein` | `alguno` | `existe` | `כלשהו` | `कोई` | `algum` | `любой` | `ใดก็ได้` | `bất_kỳ` | `任一` | `任一` |
| `arena` | `arena` | `arena` |  |  |  |  |  |  |  |  |  |  |  |  |
| `argmaxima` | `argmax` | `argmaxima` | `فهرس_الأكبر` | `argmax` | `argmáx` | `argmax` | `מיקום_מקסימום` | `argmax` | `argmáx` | `аргмакс` | `ดัชนีค่าสูงสุด` | `argmax` | `最大值索引` | `最大值索引` |
| `argminima` | `argmin` | `argminima` | `فهرس_الأصغر` | `argmin` | `argmín` | `argmin` | `מיקום_מינימום` | `argmin` | `argmín` | `аргмин` | `ดัชนีค่าต่ําสุด` | `argmin` | `最小值索引` | `最小值索引` |
| `argumenta` | `args` | `argumenta` | `وسائط` | `argumente` | `argumentos` | `arguments` | `ארגומנטים` | `तर्क` | `argumentos` | `аргументы` | `อาร์กิวเมนต์` | `đối_số` | `参数` | `引數` |
| `ut` | `as` | `ut` | `كـ` | `als` | `como` | `comme` | `כ` | `रूपमें` | `como` | `как` | `ในชื่อ` | `như` | `作为` | `作為` |
| `ascendens` | `asc` | `ascendens` | `تصاعدي` | `aufsteigend` | `ascendente` | `croissant` | `עולה` | `आरोही` | `crescente` | `возрастание` | `น้อยไปมาก` | `tăng_dần` | `升序` | `升序` |
| `adfirma` | `assert` | `adfirma` | `أكد` | `prüfe` | `afirmar` | `affirmer` | `אשר` | `पुष्टि` | `afirme` | `утверди` | `ยืนยัน` | `khẳng_định` | `断言` | `斷言` |
| `fiet` | `async` | `fiet` | `غيرمتزامن` | `asynchron` | `asíncrono` | `asynchrone` | `אסינכרוני` | `async` | `assíncrono` | `асинхронный` | `อะซิงก์` | `async` | `异步` | `異步` |
| `praeparabit` | `async_setup` | `praeparabit` | `سيهيئ` | `asynchronaufbau` | `preparará` | `préparera` | `הכן_אסינכרוני` | `पूर्वतैयारasync` | `preparará` | `подготовит` | `จะเตรียม` | `sẽ_chuẩn_bị` | `异步备置` | `準備非同步` |
| `postparabit` | `async_teardown` | `postparabit` | `سيلحق` | `asynchronabbau` | `desmontará` | `nettoiera` | `פירוק_אסינכרוני` | `पश्चतैयारasync` | `desmontará` | `очистит` | `จะหลังเตรียม` | `sẽ_sau_chuẩn_bị` | `异步收尾` | `後置準備非同步` |
| `apud` | `at` | `apud` | `عند` | `bei` | `en` | `à` | `ב` | `पर` | `em` | `при` | `ที่` | `tại` | `在` | `在` |
| `exspecta` | `await` | `exspecta` | `انتظر` | `warte` | `esperar` | `attendre` | `המתן` | `रुको` | `aguarde` | `жди` | `รอทิ้ง` | `đợi_bỏ` | `等弃` | `等棄` |
| `axis` | `axis` | `axis` | `محور` | `achse` | `eje` | `axe` | `ציר` | `अक्ष` | `eixo` | `ось` | `แกน` | `trục` | `轴` | `軸` |
| `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` | `backward` |
| `gregatim` | `batch` | `gregatim` | `دفعة` | `stapelweise` | `lote` | `lot` | `מנה` | `बैच` | `lote` | `пакетно` | `เป็นชุด` | `theo_lô` | `批量` | `批量` |
| `be` | `be` | `be` | `be` | `be` | `be` | `be` | `be` | `be` | `be` | `старший` | `be` | `be` | `大端` | `大端` |
| `metior` | `bench` | `metior` | `قس` | `messen` | `medir` | `mesurer` | `מדוד` | `मापो` | `meça` | `замер` | `วัด` | `đo_lường` | `计量` | `測量` |
| `inter` | `between` | `inter` | `بين` | `zwischen` | `entre` | `entre` | `בין` | `बीच` | `entre` | `между` | `ระหว่าง` | `giữa` | `间` | `之間` |
| `bin` | `bin` | `bin` | `ثنائي` | `bin` | `bin` | `bin` | `בינרי` | `bin` | `binário` | `двоичный` | `ฐานสอง` | `nhị_phân` | `二进制` | `二進位` |
| `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` | `binding` |
| `bits` | `bits` | `bits` | `بتات` | `bits` | `bits` | `bits` | `ביטים` | `बिट` | `bits` | `биты` | `บิต` | `bit` | `位` | `位元` |
| `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` | `bound_resource_binding` |
| `rumpe` | `break` | `rumpe` | `اكسر` | `abbruch` | `romper` | `rompre` | `שבור` | `तोड़ो` | `interrompa` | `прерви` | `หยุด` | `dừng` | `中断` | `中斷` |
| `ad` | `call` | `ad` | `اتصل` | `aufruf` | `llamar` | `appeler` | `קרא` | `सेवा` | `chame` | `вызов` | `ถึง` | `gọi` | `调用` | `端點` |
| `captura` | `capture` | `captura` | `التقاط` | `erfassend` | `captura` | `capturant` | `לכידה` | `ग्रहण` | `captura` | `захват` | `จับค่า` | `thu_giữ` | `截获` | `截獲` |
| `fer` | `carry` | `fer` | `احمل` | `übertrag` | `llevar` | `retenue` | `שא` | `वहन` | `carregue` | `перенос` | `พก` | `mang` | `携带` | `攜帶` |
| `casu` | `case` | `casu` | `حالة` | `fall` | `caso` | `cas` | `מקרה` | `स्थिति` | `caso` | `случай` | `กรณี` | `trường_hợp` | `情况` | `分支` |
| `cape` | `catch` | `cape` | `التقط` | `fange` | `capturar` | `attraper` | `תפוס` | `पकड़ो` | `capture` | `поймай` | `จับ` | `bắt` | `捕获` | `捕捉` |
| `causal` | `causal` | `causal` | `causal` | `kausal` | `causal` | `causal` | `causal` | `causal` | `causal` | `причинный` | `causal` | `causal` | `causal` | `causal` |
| `ceil` | `ceil` | `ceil` | `تقريب_لأعلى` | `aufrunden` | `techo` | `plafond` | `תקרה` | `ऊपर_पूर्णांक` | `teto` | `вверх` | `ปัดขึ้น` | `làm_tròn_lên` | `向上取整` | `向上取整` |
| `genus` | `class` | `genus` | `صنف` | `klasse` | `clase` | `classe` | `מחלקה` | `वर्ग` | `classe` | `класс` | `ชนิด` | `kiểu` | `类` | `類型` |
| `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `cli` | `консоль` | `cli` | `cli` | `命令行` | `命令行` |
| `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` | `closing` |
| `vel` | `coalesce` | `vel` | `عوض` | `sonstwert` | `suplir` | `coalescer` | `החלף_ריק` | `डिफ़ॉल्ट` | `coalesça` | `либо` | `หรือว่าง` | `hoặc_nếu_rỗng` | `兜底` | `或取` |
| `code` | `code` | `code` | `رمز` | `codepunkt` | `código` | `code` | `קוד` | `कोड` | `código` | `код` | `รหัส` | `mã` | `码点` | `碼點` |
| `columna` | `column` | `columna` | `عمود` | `spalte` | `columna` | `colonne` | `עמודה` | `कॉलम` | `coluna` | `столбец` | `คอลัมน์` | `cột` | `列` | `欄位` |
| `imperium` | `command` | `imperium` | `أمر` | `befehl` | `comando` | `commande` | `פקודה` | `आदेश` | `comando` | `команда` | `คำสั่ง` | `lệnh` | `命令` | `命令` |
| `imperia` | `commands` | `imperia` | `أوامر` | `befehle` | `comandos` | `commandes` | `פקודות` | `आदेश_सूची` | `comandos` | `команды` | `ชุดคำสั่ง` | `các_lệnh` | `命令集` | `命令集` |
| `praefixum` | `comptime` | `praefixum` | `بادئة` | `kompilierzeit` | `compilación` | `précalcul` | `בזמן_הידור` | `उपसर्ग` | `compilação` | `предвычисление` | `นำหน้า` | `tiền_tố` | `前缀` | `前綴` |
| `fixum` | `const` | `fixum` | `ثابت` | `konstante` | `constante` | `constante` | `קבוע` | `स्थिर` | `constante` | `константа` | `คงที่` | `hằng` | `常量` | `定值` |
| `perge` | `continue` | `perge` | `تابع` | `weiter` | `continuar` | `continuer` | `המשך` | `जारी` | `continue` | `продолжи` | `ไปต่อ` | `tiếp` | `继续` | `繼續` |
| `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` | `contract` |
| `conversio` | `conversion` | `conversio` | `تحويل` | `umwandlung` | `conversión` | `conversion` | `המרה` | `रूपांतरण` | `conversão` | `преобразование` | `การแปลง` | `chuyển_đổi` | `转换` | `轉換` |
| `conversion` |  |  | `حوّل` | `konvertierung` | `convertir` | `convertir` | `המר` | `बदलें` | `converter` | `конверсия` | `แปลง` | `chuyển` | `变换` | `變換` |
| `copy` | `copy` | `exemplum` | `نسخة` | `kopie` | `copiar` | `copier` | `העתק` | `प्रतिलिपि` | `cópia` | `копия` | `สำเนา` | `sao_chép` | `拷贝` | `拷貝` |
| `numeratio` | `count` | `numeratio` | `العدّ` | `anzahl` | `conteo` | `compte` | `ספירה` | `गिनती` | `contagem` | `счет` | `นับ` | `đếm` | `计数` | `計數` |
| `cursor` | `cursor` | `cursor` | `cursor` | `cursor` | `cursor` | `curseur` | `cursor` | `संकेतक` | `cursor` | `курсор` | `เคอร์เซอร์` | `con_trỏ` | `迭代器` | `迭代器` |
| `vide` | `debug` | `vide` | `شاهد` | `diagnose` | `depurar` | `déboguer` | `נפה` | `देखो` | `depure` | `отладь` | `ดู` | `xem` | `查看` | `檢視` |
| `ceterum` | `default` | `ceterum` | `افتراضي` | `standard` | `defecto` | `défaut` | `ברירת_מחדל` | `अन्यतम` | `padrão` | `прочее` | `อื่น` | `mặc_định` | `默认` | `預設` |
| `nega` | `deny` | `nega` | `امنع` | `verbiete` | `denegar` | `interdire` | `אסור` | `निषेध` | `negue` | `запрети` | `ห้าม` | `cấm` | `禁止` | `禁止` |
| `obsoletum` | `deprecated` | `obsoletum` | `مهجور` | `veraltet` | `obsoleto` | `obsolète` | `מיושן` | `अप्रचलित` | `obsoleto` | `устарело` | `เลิกใช้` | `lỗi_thời` | `已弃用` | `已棄用` |
| `descendens` | `desc` | `descendens` | `تنازلي` | `absteigend` | `descendente` | `décroissant` | `יורד` | `अवरोही` | `decrescente` | `убывание` | `มากไปน้อย` | `giảm_dần` | `降序` | `降序` |
| `probandum` | `describe` | `probandum` | `مختبر` | `beschreibe` | `describir` | `décrire` | `תאר` | `परीक्षणसमूह` | `descreva` | `опиши` | `ทดสอบชุด` | `đối_tượng_kiểm_thử` | `验题` | `測試規格` |
| `descriptio` | `description` | `descriptio` | `وصف` | `beschreibung` | `descripción` | `description` | `תיאור` | `विवरण` | `descrição` | `описание` | `คำอธิบาย` | `mô_tả` | `描述` | `描述` |
| `machina` | `device` | `machina` | `جهاز` | `gerät` | `dispositivo` | `périphérique` | `התקן` | `उपकरण` | `dispositivo` | `устройство` | `อุปกรณ์` | `thiết_bị` | `设备` | `裝置` |
| `fac` | `do` | `fac` | `افعل` | `tue` | `hacer` | `faire` | `עשה` | `करो` | `faça` | `делай` | `ทำ` | `làm` | `执行` | `執行` |
| `singula` | `each` | `singula` | `فرادى` | `jedes` | `cada` | `chaque` | `כל_אחד` | `प्रत्येक` | `cada` | `каждый` | `แต่ละ` | `từng` | `逐项` | `逐項` |
| `sin` | `elif` | `sin` | `وإلاإذا` | `sonstwenn` | `sino_si` | `sinon_si` | `אחרת_אם` | `अन्यथायदि` | `senão_se` | `иначе_если` | `ถ้าไม่ก็` | `nếukhôngthì` | `否则如果` | `否則若` |
| `idonea` | `eligible` | `idonea` | `مؤهل` | `geeignet` | `elegible` | `éligible` | `כשיר` | `योग्य` | `elegível` | `пригодный` | `เข้าเกณฑ์` | `đủ_điều_kiện` | `合格` | `合格` |
| `secus` | `else` | `secus` | `وإلا` | `sonst` | `sino` | `sinon` | `אחרת` | `अन्यथा` | `senão` | `иначе` | `มิฉะนั้น` | `khác` | `否则` | `否則` |
| `insere` | `embed` | `insere` | `تضمين` | `einbetten` | `incrustar` | `incorporer` | `שבץ` | `अंतःस्थापित` | `embuta` | `встрой` | `ฝัง` | `nhúng` | `嵌入` | `嵌入` |
| `vacua` | `empty` | `vacua` | `فارغ` | `leer` | `vacía` | `vide` | `ריקון` | `खाली` | `vazio` | `пусто` | `เซตว่าง` | `tập_rỗng` | `空集` | `空集` |
| `ordo` | `enum` | `ordo` | `ترتيب` | `aufzählung` | `enumeración` | `énumération` | `מנייה` | `क्रम` | `enumeração` | `перечисление` | `ลำดับ` | `liệt_kê` | `枚举` | `列舉` |
| `errata` | `errors` | `errata` | `مخطئ` | `fehlerfälle` | `errores` | `erreurs` | `שגיאות` | `त्रुटि` | `erros` | `ошибки` | `ข้อผิดพลาด` | `lỗi` | `勘误` | `錯誤` |
| `ante` | `exclusive` | `ante` | `قبل` | `exklusiv` | `excluyente` | `exclusif` | `בלעדי` | `पहले` | `exclusivo` | `исключая` | `ก่อน` | `trước` | `迄` | `之前` |
| `scan_exclusive` | `exclusive` | `exclusive` | `exclusive` | `exklusiv` | `excluyente` | `exclusif` | `exclusive` | `exclusive` | `exclusivo` | `исключая` | `exclusive` | `exclusive` | `exclusive` | `exclusive` |
| `exitus` | `exit` | `exitus` | `مخرج` | `beenden` | `salir` | `sortie` | `יציאה` | `निर्गम` | `saída` | `выход` | `ทางออก` | `thoát` | `退出` | `出口` |
| `erratur` | `expect_failure` | `erratur` | `توقع_الفشل` | `sollscheitern` | `fallará` | `échec` | `צפה_לכשל` | `अपेक्षित_विफलता` | `falhará` | `откажет` | `คาดหวัง_ล้มเหลว` | `mong_đợi_thất_bại` | `预期失败` | `預期失敗` |
| `externa` | `external` | `externa` | `خارجي` | `extern` | `externo` | `externe` | `חיצוני` | `बाहरी` | `externo` | `внешний` | `ภายนอก` | `ngoài` | `外部` | `外部` |
| `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `faber` | `фабер` | `faber` | `faber` | `faber` | `faber` |
| `falsum` | `false` | `falsum` | `خطأ` | `falsch` | `falso` | `faux` | `שקר` | `असत्य` | `falso` | `ложь` | `เท็จ` | `sai` | `假` | `假` |
| `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` | `field` |
| `prima` | `first` | `prima` | `الأول` | `erstes` | `primero` | `premier` | `ראשון` | `पहला` | `primeiro` | `первый` | `ตัวแรก` | `đầu_tiên` | `第一个` | `第一個` |
| `fragilis` | `flaky` | `fragilis` | `هش` | `anfällig` | `frágil` | `fragile` | `שביר` | `नाज़ुक` | `instável` | `хрупкий` | `เปราะบาง` | `mong_manh` | `易碎` | `脆弱` |
| `floor` | `floor` | `floor` | `تقريب_لأسفل` | `abrunden` | `piso` | `plancher` | `רצפה` | `नीचे_पूर्णांक` | `piso` | `вниз` | `ปัดลง` | `làm_tròn_xuống` | `向下取整` | `向下取整` |
| `functio` | `fn` | `functio` | `دالة` | `funktion` | `función` | `fonction` | `פונקציה` | `फलन` | `função` | `функция` | `ฟังก์ชัน` | `hàm` | `函数` | `函式` |
| `itera` | `for` | `itera` | `كرر` | `für` | `iterar` | `pour` | `עבור` | `दोहराओ` | `para` | `для` | `วน` | `lặp` | `遍历` | `遍歷` |
| `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` | `forma` |
| `scriptum` | `format` | `scriptum` | `حرر` | `formatiere` | `formatear` | `formater` | `עצב` | `लिखित` | `formate` | `формат` | `จารึก` | `văn_bản_hóa` | `格式化` | `格式文字` |
| `fragment` | `fragment` | `fragment` | `جزء` | `fragment` | `fragmento` | `fragment` | `שבר` | `खंड` | `fragmento` | `фрагмент` | `ส่วนย่อย` | `mảnh` | `片段` | `片段` |
| `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` | `fragment_output` |
| `ex` | `from` | `ex` | `من` | `aus` | `desde` | `de` | `מתוך` | `सेवन` | `de` | `из` | `ออก` | `từ` | `取自` | `取自` |
| `full` | `full` | `full` | `full` | `voll` | `completo` | `complet` | `full` | `full` | `completo` | `полный` | `full` | `full` | `full` | `full` |
| `futura` | `future` | `futura` | `مستقبل` | `zukunft` | `futuro` | `futur` | `עתיד` | `भविष्य` | `futuro` | `будущее` | `อนาคต` | `tương_lai` | `未来` | `未來` |
| `fiunt` | `generator` | `fiunt` | `مولد` | `generator` | `generador` | `générateur` | `מחולל` | `जनक` | `gerador` | `генератор` | `สตรีม` | `sinh` | `流` | `流` |
| `ubique` | `global` | `ubique` | `عمومي` | `global` | `global` | `global` | `גלובלי` | `वैश्विक` | `global` | `глобальный` | `โกลบอล` | `toàn_cục` | `全局` | `全局` |
| `custodi` | `guard` | `custodi` | `احرس` | `wächter` | `custodiar` | `garde` | `שמור` | `रक्षक` | `guarda` | `огради` | `คุ้มครอง` | `canh_gác` | `守护` | `守衛` |
| `half` | `half` | `half` | `half` | `halb` | `mitad` | `moitié` | `half` | `half` | `metade` | `половина` | `half` | `half` | `half` | `half` |
| `half_even` | `half_even` | `half_even` | `نصف_زوجي` | `geraderunden` | `bancario` | `bancaire` | `חצי_זוגי` | `अर्ध_सम` | `bancário` | `банковское` | `ปัดครึ่งเป็นคู่` | `nửa_chẵn` | `半数取偶` | `半數取偶` |
| `hex` | `hex` | `hex` | `ست_عشري` | `hex` | `hex` | `hex` | `הקס` | `hex` | `hexa` | `шестнадцатеричный` | `ฐานสิบหก` | `thập_lục_phân` | `十六进制` | `十六進位` |
| `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` | `hir-direct` |
| `si` | `if` | `si` | `إذا` | `wenn` | `si` | `si` | `אם` | `यदि` | `se` | `если` | `ถ้า` | `nếu` | `如果` | `若` |
| `implet` | `implements` | `implet` | `حقق` | `implementiert` | `implementa` | `implémente` | `מממש` | `लागूकरता` | `implementa` | `реализует` | `เติมเต็ม` | `thực_thi` | `实现` | `實作` |
| `importa` | `import` | `importa` | `استورد` | `importiere` | `importar` | `importer` | `ייבא` | `आयात` | `importe` | `импорт` | `นำเข้า` | `nhập` | `导入` | `匯入` |
| `scan_inclusive` | `inclusive` | `inclusive` | `inclusive` | `inklusiv` | `incluyente` | `inclusif` | `inclusive` | `inclusive` | `inclusivo` | `включая` | `inclusive` | `inclusive` | `inclusive` | `inclusive` |
| `usque` | `inclusive` | `usque` | `حتى` | `inklusiv` | `incluyente` | `inclusif` | `כולל` | `तक` | `inclusivo` | `включая` | `จนถึง` | `tới` | `到` | `直到` |
| `implendum` | `interface` | `implendum` | `عقد` | `schnittstelle` | `interfaz` | `interface` | `ממשק` | `अनुबन्ध` | `interface` | `интерфейс` | `สัญญา` | `giao_ước` | `契约` | `待實作介面` |
| `interleaved` | `interleaved` | `interleaved` | `interleaved` | `verschränkt` | `intercalado` | `entrelacé` | `interleaved` | `interleaved` | `intercalado` | `чередуемый` | `interleaved` | `interleaved` | `interleaved` | `interleaved` |
| `interna` | `internal` | `interna` | `داخلي` | `intern` | `interno` | `interne` | `פנימי` | `आंतरिक` | `interno` | `внутренний` | `ภายในองค์กร` | `nội_bộ` | `内部` | `內部` |
| `est` | `is` | `est` | `هو` | `ist` | `es` | `est` | `הוא` | `है` | `é` | `есть` | `เป็น` | `là` | `是` | `是` |
| `json` | `json` | `json` | `جسون` | `json` | `json` | `json` | `גסון` | `json` | `json` | `джейсон` | `json` | `json` | `json` | `JSON` |
| `nucleum` | `kernel` | `nucleum` | `نواة` | `kern` | `núcleo` | `noyau` | `גרעין` | `कर्नेल` | `núcleo` | `ядро` | `เคอร์เนล` | `hạt_nhân` | `内核` | `內核` |
| `clausura` | `lambda` | `clausura` | `إغلاق` | `lambda` | `clausura` | `lambda` | `למבדה` | `समापन` | `lambda` | `лямбда` | `ปิดล้อม` | `đóng` | `闭包` | `閉包` |
| `lane` | `lane` | `lane` | `مسار` | `spur` | `carril` | `voie` | `נתיב` | `लेन` | `raia` | `полоса` | `เลน` | `làn` | `车道` | `車道` |
| `le` | `le` | `le` | `le` | `le` | `le` | `le` | `le` | `le` | `le` | `младший` | `le` | `le` | `小端` | `小端` |
| `sit` | `let` | `sit` | `ليكن` | `sei` | `sea` | `soit` | `יהי` | `बैठा` | `seja` | `пусть` | `กำหนด` | `đặt` | `设` | `設為` |
| `lineam` | `line` | `lineam` | `سطرا` | `zeile` | `línea` | `ligne` | `שורה` | `पंक्ति` | `linha` | `строка` | `บรรทัด` | `dòng` | `行` | `行` |
| `longum` | `long` | `longum` | `مفصل` | `lang` | `largo` | `long` | `ארוך` | `विस्तृत` | `longo` | `длинный` | `ยาว` | `dài` | `详` | `詳` |
| `inferior` | `lower` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `תחתון` | `inferior` | `inferior` | `inferior` | `inferior` | `inferior` | `下界` | `inferior` |
| `incipit` | `main` | `incipit` | `بداية` | `start` | `inicio` | `principal` | `ראשי` | `आरंभ` | `principal` | `начало` | `เริ่ม` | `bắt_đầu` | `入口` | `入口` |
| `mapa` | `map` | `mapa` | `ماثل` | `zuordnen` | `transformar` | `transformer` | `מיפוי` | `मैपो` | `transforme` | `отображение` | `แมป` | `chiếu` | `映照` | `映射` |
| `discerne` | `match` | `discerne` | `طابق` | `unterscheide` | `emparejar` | `selon` | `התאם` | `मिलाओ` | `combine` | `сопоставь` | `แยก` | `phân_tích` | `匹配` | `比對` |
| `maxima` | `max` | `maxima` | `الأقصى` | `max` | `máximo` | `max` | `מקסימום` | `अधिकतम` | `máx` | `макс` | `สูงสุด` | `lớn_nhất` | `最大` | `最大` |
| `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` | `meta` |
| `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` | `methodus` |
| `minima` | `min` | `minima` | `الأدنى` | `min` | `mínimo` | `min` | `מינימום` | `न्यूनतम` | `mín` | `мин` | `ต่ำสุด` | `nhỏ_nhất` | `最小` | `最小` |
| `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` | `mir` |
| `regio` | `module` | `regio` | `وحدة` | `modul` | `módulo` | `module` | `מודול` | `क्षेत्र` | `módulo` | `модуль` | `โมดูล` | `vùng` | `模块` | `模組` |
| `in` | `mut` | `varia` | `قابل_للتغيير` | `änderbar` | `mutable` | `mutable` | `הפניה_משתנה` | `परिवर्तनीय` | `mutável` | `изменяемый` | `แก้ไขได้` | `khả_biến` | `可变` | `可變` |
| `varia` | `mut` | `varia` | `قابل_للتغيير` | `änderbar` | `mutable` | `mutable` | `משתנה` | `परिवर्तनीय` | `mutável` | `изменяемый` | `แก้ไขได้` | `khả_biến` | `可变` | `可變` |
| `nomen` | `name` | `nomen` | `اسم` | `name` | `nombre` | `nom` | `שם` | `नाम` | `nome` | `имя` | `ชื่อ` | `tên` | `名称` | `名稱` |
| `nonnumerus` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` |
| `non` | `not` | `non` | `ليس` | `nicht` | `no` | `non` | `לא` | `नहीं` | `não` | `не` | `ไม่` | `không` | `非` | `非` |
| `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` | `note` |
| `nulla` | `null` | `nulla` | `غائب` | `null` | `nulo` | `nul` | `ריק` | `अभाव` | `nulo` | `нуль` | `ขาดหาย` | `vắng` | `缺失` | `缺失` |
| `oct` | `oct` | `oct` | `ثماني` | `okt` | `oct` | `oct` | `אוקטלי` | `oct` | `octal` | `восьмеричный` | `ฐานแปด` | `bát_phân` | `八进制` | `八進位` |
| `solum` | `only` | `solum` | `فقط` | `nur` | `solo` | `seul` | `רק` | `केवल` | `somente` | `только` | `เฉพาะ` | `chỉ` | `仅` | `僅限` |
| `solum_in` | `only_in` | `solum_in` | `حصري` | `ausschließlich` | `únicamente` | `uniquement` | `רק_ב` | `केवलमें` | `unicamente` | `исключительно` | `เฉพาะใน` | `chỉ_trong` | `仅于` | `僅限於` |
| `aperi` | `open` | `aperi` |  |  |  |  |  |  |  |  |  |  |  |  |
| `operandus` | `operand` | `operandus` | `معامل` | `operand` | `operando` | `opérande` | `אופרנד` | `ऑपरेंड` | `operando` | `операнд` | `ตัวถูกดำเนินการ` | `toán_hạng` | `操作数` | `操作數` |
| `optio` | `option` | `optio` | `خيار` | `option` | `opción` | `option` | `אפשרות` | `विकल्प` | `opção` | `опция` | `ตัวเลือก` | `tùy_chọn` | `选项` | `選項` |
| `sponte` | `optional` | `sponte` | `اختياري` | `optional` | `opcional` | `optionnel` | `רשותי` | `स्वेच्छा` | `opcional` | `опциональный` | `สมัครใจ` | `tự_nguyện` | `可选` | `可選` |
| `optiones` | `options` | `optiones` | `خيارات` | `optionen` | `opciones` | `options` | `אפשרויות` | `चयन` | `opções` | `параметры` | `ทางเลือก` | `lựa_chọn` | `可选项` | `可選項` |
| `aut` | `or` | `aut` | `أو` | `oder` | `o` | `ou` | `או` | `या` | `ou` | `или` | `หรือ` | `hoặc` | `或` | `或` |
| `scan_order` | `order` | `order` | `order` | `reihenfolge` | `orden` | `ordre` | `order` | `order` | `ordem` | `порядок` | `order` | `order` | `order` | `order` |
| `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` | `ordering` |
| `own` | `own` | `penes` | `ملك` | `eigen` | `poseer` | `acquérir` | `בעלות` | `स्वामित्व` | `posse` | `владение` | `เป็นเจ้าของ` | `sở_hữu` | `拥有` | `擁有` |
| `pagina` | `page` | `pagina` | `صفحة` | `seite` | `página` | `page` | `עמוד` | `पृष्ठ` | `página` | `страница` | `หน้า` | `trang` | `页` | `頁` |
| `mori` | `panic` | `mori` | `انهر` | `panik` | `pánico` | `paniquer` | `התרסק` | `मरोजाओ` | `pânico` | `паника` | `ตาย` | `chết` | `崩溃` | `崩潰` |
| `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` | `param` |
| `tacet` | `pass` | `tacet` | `صمت` | `leerlauf` | `pasar` | `passer` | `דלג` | `मौन` | `passe` | `бездействие` | `เงียบ` | `im_lặng` | `静默` | `靜默` |
| `pro` | `per` | `pro` | `حسب` | `je` | `por` | `par` | `לכל` | `अनुसार` | `por` | `на` | `ตาม` | `theo` | `按` | `按` |
| `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` | `pipeline` |
| `punctum` | `point` | `punctum` |  |  |  |  |  |  |  |  |  |  |  |  |
| `nota` | `print` | `nota` | `اعرض` | `drucke` | `imprimir` | `afficher` | `הדפס` | `दिखाओ` | `imprima` | `печатай` | `บันทึก` | `ghi_chú` | `显示` | `註記` |
| `privata` | `private` | `privata` | `خاص` | `privat` | `privado` | `privé` | `פרטי` | `निजी` | `privado` | `приватный` | `ส่วนตัว` | `riêng_tư` | `私有` | `私有` |
| `factum` | `product` | `factum` | `حاصل_الضرب` | `produkt` | `producto` | `produit` | `מכפלה` | `गुणनफल` | `produto` | `произведение` | `ผลคูณ` | `tích` | `求积` | `求積` |
| `protecta` | `protected` | `protecta` | `محمي` | `geschützt` | `protegido` | `protégé` | `מוגן` | `संरक्षित` | `protegido` | `защищенный` | `ป้องกัน` | `bảo_vệ` | `保护` | `保護` |
| `publica` | `public` | `publica` | `عام` | `öffentlich` | `público` | `public` | `ציבורי` | `सार्वजनिक` | `público` | `публичный` | `สาธารณะ` | `công_khai` | `公开` | `公開` |
| `purus` | `pure` | `purus` | `نقي` | `rein` | `puro` | `pur` | `טהור` | `शुद्ध` | `puro` | `чистый` | `บริสุทธิ์` | `thuần` | `纯` | `純` |
| `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `radix` | `радикс` | `radix` | `radix` | `radix` | `radix` |
| `ab` | `range` | `ab` | `نطاق` | `bereich` | `rango` | `plage` | `טווח` | `सीमा` | `faixa` | `диапазон` | `ช่วง` | `khoảng` | `范围` | `範圍` |
| `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` | `ratio` |
| `lege` | `read` | `lege` | `اقرأ` | `lies` | `leer` | `lire` | `קרא_קלט` | `पढ़ो` | `leia` | `читай` | `อ่าน` | `đọc` | `读取` | `讀取` |
| `immutata` | `readonly` | `immutata` | `ثابتة` | `schreibgeschützt` | `inmutable` | `immuable` | `לקריאה_בלבד` | `अपरिवर्तित` | `imutável` | `неизменяемый` | `ไม่เปลี่ยนแปลง` | `bất_biến` | `不变` | `不變` |
| `reducta` | `reduce` | `reducta` | `اختزل` | `reduziere` | `reducir` | `réduire` | `צמצם` | `समेटो` | `reduza` | `свертка` | `ลดรูป` | `rút_gọn` | `归约` | `歸約` |
| `de` | `ref` | `de` | `عن` | `verweis` | `ref` | `réf` | `הפניה` | `से` | `ref` | `ссылка` | `จาก` | `ra` | `借自` | `從` |
| `reice` | `reject` | `reice` | `ارفض` | `ablehnen` | `rechazar` | `rejeter` | `אלא_אם` | `अस्वीकार` | `rejeite` | `отклони` | `ปฏิเสธ` | `từ_chối` | `拒绝` | `拒絕` |
| `laxus` | `relaxed` | `laxus` | `مسترخ` | `gelockert` | `relajado` | `relâché` | `רפוי` | `शिथिल` | `relaxado` | `ослабленный` | `ผ่อนปรน` | `nới_lỏng` | `宽松` | `寬鬆` |
| `verte` | `rename` | `verte` | `إعادة_تسمية` | `umbenennen` | `renombrar` | `renommer` | `שנה_שם` | `नाम_बदलें` | `renomeie` | `переименуй` | `เปลี่ยนชื่อ` | `đổi_tên` | `改名` | `改名` |
| `repete` | `repeat` | `repete` | `معاد` | `wiederhole` | `repetir` | `répéter` | `חזור` | `पुनरावृत्ति` | `repita` | `повтори` | `ทำซ้ำ` | `lặp_lại` | `重复` | `重複` |
| `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` | `replace` |
| `requirit` | `require` | `requirit` | `يتطلب` | `erfordert` | `requerir` | `exiger` | `דרוש` | `आवश्यक` | `exija` | `требуй` | `ต้องการ` | `yêu_cầu` | `需求` | `需要` |
| `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` | `resource_binding` |
| `ceteri` | `rest` | `ceteri` | `باقي` | `rest` | `resto` | `reste` | `שאר` | `बाकी` | `resto` | `остаток` | `ที่เหลือ` | `còn_lại` | `其余` | `其餘` |
| `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` | `retired` |
| `redde` | `return` | `redde` | `أعد` | `rückgabe` | `devolver` | `retourner` | `החזר` | `लौटाओ` | `retorne` | `верни` | `คืน` | `trả` | `返回` | `傳回` |
| `retro` | `reverse` | `retro` | `عكس` | `rückwärts` | `inverso` | `inverse` | `הפוך` | `उलटा` | `reverso` | `обратно` | `ย้อนกลับ` | `ngược` | `逆向` | `逆向` |
| `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` | `role` |
| `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` | `route` |
| `scan` | `scan` | `scan` | `scan` | `scan` | `escanear` | `balayage` | `scan` | `scan` | `varredura` | `скан` | `scan` | `scan` | `scan` | `scan` |
| `schema` | `schema` | `schema` | `مخطط` | `schema` | `esquema` | `schéma` | `סכמה` | `स्कीमा` | `esquema` | `схема` | `สคีมา` | `lược_đồ` | `架构` | `結構` |
| `ego` | `self` | `ego` | `ذات` | `selbst` | `propio` | `soi` | `עצמי` | `मैं` | `próprio` | `сам` | `ตัวฉัน` | `tôi` | `自身` | `自身` |
| `praepara` | `setup` | `praepara` | `جهز` | `aufbau` | `preparar` | `préparer` | `הכן` | `पूर्वतैयार` | `prepare` | `подготовка` | `เตรียม` | `chuẩn_bị` | `备置` | `準備` |
| `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` | `shader_contract` |
| `commune` | `shared` | `commune` | `مشترك` | `geteilt` | `compartido` | `partagé` | `משותף` | `साझा` | `compartilhado` | `общий` | `ใช้ร่วม` | `dùng_chung` | `共享` | `共享` |
| `brevis` | `short` | `brevis` | `مختصر` | `kurz` | `corto` | `court` | `קצר` | `संक्षिप्त` | `curto` | `краткий` | `สั้น` | `ngắn` | `简` | `簡` |
| `signatus` | `signed` | `signatus` | `بإشارة` | `vorzeichenbehaftet` | `signado` | `signé` | `עם_סימן` | `चिह्नित` | `sinalizado` | `знаковый` | `มีเครื่องหมาย` | `có_dấu` | `有符号` | `有號` |
| `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` | `since` |
| `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` | `sinking` |
| `magnitudo` | `size` | `magnitudo` | `حجم` | `größe` | `tamaño` | `taille` | `גודל` | `आकार` | `tamanho` | `размер` | `ขนาด` | `kích_thước` | `维度` | `尺寸` |
| `omitte` | `skip` | `omitte` | `أهمل` | `überspringe` | `omitir` | `ignorer` | `דלג_בדיקה` | `छोड़ो` | `pule` | `пропусти` | `ละเว้น` | `bỏ_qua` | `跳过` | `略過` |
| `ordinata` | `sort` | `ordinata` | `رتب` | `sortiere` | `ordenar` | `trier` | `מיין` | `क्रमबद्ध_करो` | `ordene` | `сортировка` | `เรียง` | `sắp_xếp` | `排序` | `排序` |
| `spatium` | `space` | `spatium` |  |  |  |  |  |  |  |  |  |  |  |  |
| `sparge` | `spread` | `sparge` | `انشر` | `entpacke` | `expandir` | `étaler` | `פזר` | `फैलाओ` | `espalhe` | `раскрой` | `กระจาย` | `rải` | `展开` | `展開` |
| `generis` | `static` | `generis` | `سكوني` | `statisch` | `estático` | `statique` | `סטטי` | `स्थैतिक` | `estático` | `статический` | `สถิต` | `tĩnh` | `静态` | `靜態` |
| `per` | `step` | `per` | `كل` | `schritt` | `paso` | `pas` | `צעד` | `प्रति` | `passo` | `шаг` | `ต่อ` | `qua` | `步` | `每` |
| `siste` | `stop` | `siste` | `توقف` | `stopp` | `detener` | `arrêter` | `עצור` | `रुकें` | `pare` | `стоп` | `ยุติ` | `ngừng` | `停止` | `停止` |
| `flumen` | `stream` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` | `flumen` |
| `summa` | `sum` | `summa` | `المجموع` | `summe` | `suma` | `somme` | `סכום` | `योग` | `soma` | `сумма` | `ผลรวม` | `tổng` | `求和` | `求和` |
| `elige` | `switch` | `elige` | `اختر` | `wähle` | `elegir` | `choisir` | `החלף` | `चुनो` | `escolha` | `выбери` | `เลือก` | `chọn` | `选择` | `選擇` |
| `tag` | `tag` | `tag` | `وسم` | `marke` | `etiqueta` | `étiquette` | `תג` | `टैग` | `etiqueta` | `метка` | `แท็ก` | `nhãn` | `标签` | `標籤` |
| `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` | `target` |
| `postpara` | `teardown` | `postpara` | `لاحق` | `abbau` | `desmontar` | `nettoyer` | `פירוק` | `पश्चतैयार` | `desmonte` | `очистка` | `หลังเตรียม` | `sau_chuẩn_bị` | `收尾` | `後置準備` |
| `proba` | `test` | `proba` | `اختبر` | `test` | `prueba` | `test` | `בדוק` | `परीक्षण` | `teste` | `тест` | `ทดสอบ` | `kiểm_thử` | `测试` | `測試` |
| `ergo` | `then` | `ergo` | `إذن` | `dann` | `entonces` | `alors` | `אז` | `अतः` | `então` | `тогда` | `ดังนั้น` | `do_đó` | `则` | `則` |
| `filum` | `thread` | `filum` | `خيط` | `strang` | `hilo` | `fil` | `חוט` | `धागा` | `fio` | `поток` | `เส้นใย` | `sợi` | `线程` | `執行緒` |
| `iace` | `throw` | `iace` | `ارم` | `wirf` | `lanzar` | `lever` | `זרוק` | `इधरफेंको` | `lance` | `брось` | `โยน` | `ném` | `抛错` | `拋出` |
| `iacit` | `throws` | `iacit` | `يرمي` | `wirft` | `lanza` | `lève` | `זורק` | `फेंकता` | `lança` | `бросает` | `โยนผล` | `ném_lỗi` | `可抛` | `可拋` |
| `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` | `tier` |
| `temporis` | `timeout` | `temporis` | `زمني` | `zeitlimit` | `plazo` | `délai` | `זמן_קצוב` | `समय` | `prazo` | `таймаут` | `เวลา` | `thời_gian` | `时限` | `時限` |
| `futurum` | `todo` | `futurum` | `مستقبلي` | `unerledigt` | `pendiente` | `prévu` | `לעשות` | `लंबित` | `pendente` | `предстоит` | `ค้าง` | `việc_cần_làm` | `预期` | `預期` |
| `scan_total` | `total` | `total` | `total` | `gesamt` | `total` | `total` | `total` | `total` | `total` | `итог` | `total` | `total` | `total` | `total` |
| `capta` | `trap` | `capta` | `فخ` | `abfangen` | `atrapar` | `piéger` | `מלכודת` | `जाल` | `intercepte` | `перехвати` | `ดัก` | `bẫy` | `陷阱` | `陷阱` |
| `verum` | `true` | `verum` | `صواب` | `wahr` | `verdadero` | `vrai` | `אמת` | `सत्य` | `verdadeiro` | `истина` | `จริง` | `đúng` | `真` | `真` |
| `trunc` | `trunc` | `trunc` | `اقتطع` | `abschneiden` | `truncar` | `troncature` | `קטוע` | `काटो` | `truncado` | `усечение` | `ตัดทิ้ง` | `cắt_bỏ` | `截断` | `截斷` |
| `iuncta` | `tuple` | `iuncta` | `توبل` | `tupel` | `tupla` | `tuple` | `רשומה` | `टपल` | `tupla` | `кортеж` | `ทูเพิล` | `bộ` | `元组` | `元組` |
| `typus` | `type` | `typus` | `نمط` | `typenalias` | `tipo` | `type` | `טיפוס` | `प्रकार` | `tipo` | `тип` | `ชนิดนามแฝง` | `kiểu_tên` | `类型` | `型別` |
| `discretio` | `union` | `discretio` | `تمايز` | `vereinigung` | `unión` | `union` | `איחוד` | `विभेद` | `união` | `объединение` | `สหภาพแยก` | `hợp_nhất` | `判别` | `分支聯集` |
| `intutus` | `unsafe` | `intutus` | `غير_آمن` | `unsicher` | `inseguro` | `risqué` | `לא_בטוח` | `असुरक्षित` | `inseguro` | `небезопасный` | `ไม่ปลอดภัย` | `không_an_toàn` | `不安全` | `不安全` |
| `insignatus` | `unsigned` | `insignatus` | `بلا_إشارة` | `vorzeichenlos` | `sin_signo` | `non_signé` | `ללא_סימן` | `अचिह्नित` | `sem_sinal` | `беззнаковый` | `ไม่มีเครื่องหมาย` | `không_dấu` | `无符号` | `無號` |
| `nondum` | `unstable` | `nondum` | `غير_مستقر` | `instabil` | `inestable` | `instable` | `לא_יציב` | `अस्थिर` | `experimental` | `нестабильный` | `ไม่เสถียร` | `không_ổn_định` | `不稳定` | `不穩定` |
| `donec` | `until` | `donec` | `إلى_أن` | `bis` | `hasta` | `jusque` | `עד_ש` | `तबतक` | `até` | `до` | `จนกว่า` | `đến_khi` | `直到` | `直至` |
| `superior` | `upper` | `superior` | `superior` | `superior` | `superior` | `superior` | `עליון` | `superior` | `superior` | `superior` | `superior` | `superior` | `上界` | `superior` |
| `finge` | `variant` | `finge` | `أنشئ` | `variante` | `variante` | `variante` | `וריאנט` | `गढ़ो` | `variante` | `вариант` | `สร้าง` | `tạo` | `构造` | `虛構` |
| `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` | `varying` |
| `versio` | `version` | `versio` | `إصدار` | `version` | `versión` | `version` | `גרסה` | `संस्करण` | `versão` | `версия` | `เวอร์ชัน` | `phiên_bản` | `版本` | `版本` |
| `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` | `vertex_layout` |
| `via` | `via` | `via` | `عبر` | `über` | `vía` | `via` | `דרך` | `द्वारा` | `via` | `через` | `ผ่านทาง` | `thông_qua` | `经由` | `經由` |
| `visibilitas` | `visibility` | `visibilitas` | `الظهور` | `sichtbarkeit` | `visibilidad` | `visibilité` | `נראות` | `दृश्यता` | `visibilidade` | `видимость` | `การมองเห็น` | `hiển_thị` | `可见性` | `可見性` |
| `mone` | `warn` | `mone` | `نبه` | `warne` | `advertir` | `avertir` | `הזהר` | `चेताओ` | `alerte` | `предупреди` | `เตือน` | `cảnh_báo` | `警告` | `警告` |
| `ubi` | `when` | `ubi` | `عندما` | `falls` | `cuando` | `quand` | `כאשר` | `जब` | `quando` | `когда` | `เมื่อ` | `khi` | `每当` | `每當` |
| `dum` | `while` | `dum` | `طالما` | `solange` | `mientras` | `pendant` | `בעוד` | `जबतक` | `enquanto` | `пока` | `ขณะ` | `trong_khi` | `当` | `當` |
| `cum` | `with` | `cum` | `مع` | `mit` | `con` | `avec` | `עם` | `साथ` | `com` | `с` | `พร้อม` | `cùng` | `与` | `與` |
| `intra` | `within` | `intra` | `ضمن` | `innerhalb` | `dentro` | `dans` | `בתוך` | `भीतर` | `dentro` | `внутри` | `ภายใน` | `trong` | `内` | `內含` |
| `sine` | `without` | `sine` |  |  |  |  |  |  |  |  |  |  |  |  |
| `verbum` | `word` | `verbum` | `كلمة` | `wort` | `palabra` | `mot` | `מילה` | `शब्द` | `palavra` | `слово` | `คำ` | `từ_máy` | `词` | `詞` |
| `modulus` | `wrapping` | `modulus` | `حلقة` | `zyklisch` | `modular` | `modulaire` | `עטיפה` | `मॉड्यूल` | `modular` | `циклический` | `โมดูลัส` | `môđun` | `模数` | `模數` |
| `scribe` | `write` | `scribe` | `اكتب` | `schreibe` | `escribir` | `écrire` | `כתוב` | `लिखो` | `escreva` | `пиши` | `เขียน` | `viết` | `写入` | `寫出` |
| `cede` | `yield` | `cede` | `سلم` | `liefere` | `ceder` | `produire` | `הנב` | `आगेबढ़ो` | `ceda` | `уступи` | `ให้` | `nhường` | `让出` | `讓出` |

## Types

| Identity | English | Latin | ar | de | es | fr | he | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quidlibet` | `any` | `quidlibet` | `مهما` | `beliebig` | `cualquiera` | `quelconque` | `כלשהו_טיפוס` | `कुछभी` | `qualquer` | `всякое` | `อะไรก็ได้` | `bất_kỳ` | `任意` | `任意值` |
| `ArithmeticaFault` | `ArithmeticFault` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmetikFehler` | `FalloAritmético` | `FauteArithmétique` | `ArithmeticaFault` | `ArithmeticaFault` | `FalhaAritmética` | `СбойАрифметики` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmeticaFault` | `ArithmeticaFault` |
| `ascii` | `ascii` | `ascii` | `أسكي` | `ascii` | `ascii` | `ascii` | `אסקי` | `ascii` | `ascii` | `аски` | `ascii` | `ascii` | `窄字串` | `ascii` |
| `fiet` | `async` | `fiet` |  |  |  |  |  |  |  |  |  |  |  |  |
| `atomic` | `atomic` | `atomic` | `ذري` | `atomar` | `atómico` | `atomique` | `אטומי` | `परमाणु` | `atômico` | `атомарный` | `อะตอมิก` | `nguyên_tử` | `原子` | `原子` |
| `bits` | `bits` | `bits` | `بتات` | `bits` | `bits` | `bits` | `ביטים` | `बिट` | `bits` | `биты` | `บิต` | `bit` | `位` | `位元` |
| `bivalens` | `bool` | `bivalens` | `منطقي` | `boolesch` | `booleano` | `booléen` | `בוליאני` | `तार्किक` | `booleano` | `булево` | `ตรรกะ` | `logic` | `布尔` | `布林` |
| `census` | `census` | `census` | `تعداد` | `zählung` | `censo` | `recensement` | `מפקד` | `गणना` | `censo` | `сводка` | `สำมะโน` | `điều_tra` | `普查` | `普查` |
| `sermo` | `channel` | `sermo` | `قناة` | `kanal` | `canal` | `canal` | `ערוץ` | `चैनल` | `canal` | `канал` | `ช่องทาง` | `kênh` | `通道` | `通道` |
| `clampa` | `clamp` | `clampa` | `تثبيت_الحافة` | `begrenzt` | `acotado` | `borné` | `הצמד_קצה` | `किनारा_स्थिर` | `limitado` | `ограничение` | `ตรึงขอบ` | `kẹp_biên` | `钳制` | `鉗制` |
| `complexus` | `complex` | `complexus` | `مركب` | `komplex` | `complejo` | `complexe` | `מרוכב` | `सम्मिश्र` | `complexo` | `комплексное` | `เชิงซ้อน` | `phức` | `复数` | `複數` |
| `ConversioFault` | `ConversionFault` | `ConversioFault` | `ConversioFault` | `UmwandlungsFehler` | `FalloConversión` | `FauteConversion` | `ConversioFault` | `ConversioFault` | `FalhaConversão` | `СбойПреобразования` | `ConversioFault` | `ConversioFault` | `ConversioFault` | `ConversioFault` |
| `decimalis` | `decimal` | `decimalis` | `عشري` | `dezimal` | `decimal` | `décimal` | `עשרוני` | `दशमलव` | `decimal` | `десятичное` | `ทศนิยม` | `số_thập_phân` | `十进制` | `十進制` |
| `erratum` | `error` | `erratum` | `خلل` | `fehler` | `error` | `erreur` | `שגיאה` | `गलती` | `erro` | `ошибка` | `ความผิดพลาด` | `sai_lầm` | `错误` | `失誤` |
| `filtrum` | `filter` | `filtrum` | `مرشح` | `filter` | `filtro` | `filtre` | `מסנן` | `फ़िल्टर` | `filtro` | `фильтр` | `ตัวกรอง` | `bộ_lọc` | `过滤器` | `篩選器` |
| `fractus` | `float` | `fractus` | `كسر` | `gleitkomma` | `flotante` | `flottant` | `צף` | `भिन्न` | `flutuante` | `вещественное` | `เศษ` | `thập_phân` | `小数` | `小數` |
| `scrinium` | `frame` | `scrinium` | `إطار` | `rahmen` | `marco` | `trame` | `מסגרת` | `फ़्रेम` | `quadro` | `кадр` | `เฟรม` | `khung` | `帧` | `幀` |
| `fiunt` | `generator` | `fiunt` |  |  |  |  |  |  |  |  |  |  |  |  |
| `heap` | `heap` | `heap` | `heap` | `heap` | `heap` | `heap` | `ערימה` | `heap` | `heap` | `heap` | `heap` | `heap` | `heap` | `heap` |
| `IndexFault` | `IndexFault` | `IndexFault` | `IndexFault` | `IndexFehler` | `FalloÍndice` | `FauteIndice` | `IndexFault` | `IndexFault` | `FalhaÍndice` | `СбойИндекса` | `IndexFault` | `IndexFault` | `IndexFault` | `IndexFault` |
| `instans` | `instant` | `instans` | `لحظة` | `zeitpunkt` | `instante` | `instant` | `רגע` | `क्षण` | `instante` | `момент` | `อินสแตนซ์` | `thời_điểm` | `时刻` | `執行個體` |
| `json` | `json` | `json` | `جسون` | `json` | `json` | `json` | `גסון` | `json` | `json` | `джейсон` | `json` | `json` | `json` | `JSON` |
| `tabulae` | `ledger` | `tabulae` | `دفتر` | `register` | `libro` | `registre` | `פנקס` | `बही` | `razão` | `реестр` | `สมุดบัญชี` | `sổ_cái` | `账本` | `帳本` |
| `lista` | `list` | `lista` | `قائمة` | `liste` | `lista` | `liste` | `רשימה` | `सूची` | `lista` | `список` | `รายการ` | `danh_sách` | `列表` | `列表` |
| `tabula` | `map` | `tabula` | `جدول` | `zuordnung` | `mapa` | `table` | `מפה` | `तालिका` | `mapa` | `словарь` | `ตาราง` | `bảng` | `映射` | `表格` |
| `MapFault` | `MapFault` | `MapFault` | `MapFault` | `ZuordnungsFehler` | `FalloMapa` | `FauteTable` | `MapFault` | `MapFault` | `FalhaMapa` | `СбойСловаря` | `MapFault` | `MapFault` | `MapFault` | `MapFault` |
| `matrix` | `matrix` | `matrix` | `مصفوفة` | `matrix` | `matriz` | `matrice` | `מטריצה` | `आव्यूह` | `matriz` | `матрица` | `เมทริกซ์` | `ma_trận` | `矩阵` | `矩陣` |
| `numquam` | `never` | `numquam` | `أبدا` | `niemals` | `nunca` | `jamais` | `לעולם_לא` | `कभीनहीं` | `nunca` | `никогда` | `ไม่เคย` | `không_bao_giờ` | `永不` | `永不` |
| `nihil` | `none` | `nihil` | `لاشيء` | `nichts` | `nada` | `rien` | `כלום` | `कुछनहीं` | `nenhum` | `ничто` | `ไม่มี` | `hư_không` | `无` | `無` |
| `objectum` | `object` | `objectum` | `كائن` | `objekt` | `objeto` | `objet` | `עצם` | `वस्तु` | `objeto` | `объект` | `ออบเจ็กต์` | `đối_tượng` | `对象` | `物件` |
| `paginae` | `pages` | `paginae` | `صفحات` | `seiten` | `páginas` | `pages` | `עמודים` | `पृष्ठ` | `páginas` | `страницы` | `หน้า` | `trang` | `页` | `頁` |
| `queue` | `queue` | `queue` | `طابور` | `warteschlange` | `cola` | `file` | `תור` | `कतार` | `fila` | `очередь` | `คิว` | `hàng_đợi` | `队列` | `佇列` |
| `intervallum` | `range` | `intervallum` | `فترة` | `intervall` | `intervalo` | `intervalle` | `מרווח` | `अंतराल` | `intervalo` | `интервал` | `อันตรภาค` | `miền` | `区间` | `區間` |
| `RangeFault` | `RangeFault` | `RangeFault` | `RangeFault` | `BereichsFehler` | `FalloRango` | `FautePlage` | `RangeFault` | `RangeFault` | `FalhaIntervalo` | `СбойДиапазона` | `RangeFault` | `RangeFault` | `RangeFault` | `RangeFault` |
| `rationalis` | `rational` | `rationalis` | `نسبي` | `rational` | `racional` | `rationnel` | `רציונלי` | `परिमेय` | `racional` | `рациональное` | `ตรรกยะ` | `hữu_tỉ` | `有理数` | `有理數` |
| `tuus` | `receive` | `tuus` | `استقبال` | `empfänger` | `recibir` | `réception` | `קבלה` | `पाना` | `recepção` | `прием` | `รับ` | `nhận` | `接收` | `接收` |
| `ratio` | `record` | `ratio` | `سجل` | `datensatz` | `registro` | `enregistrement` | `רשומת_שדות` | `अभिलेख` | `registro` | `запись` | `บันทึก` | `bản_ghi` | `记录` | `記錄` |
| `reflexa` | `reflect` | `reflexa` | `انعكاس_الحافة` | `gespiegelt` | `reflejo` | `reflété` | `שקף_קצה` | `किनारा_परावर्तन` | `reflexão` | `отражение` | `สะท้อนขอบ` | `phản_xạ_biên` | `反射` | `反射` |
| `regex` | `regex` | `regex` | `تعبير` | `regex` | `regex` | `regex` | `ביטוי_רגולרי` | `regex` | `regex` | `регвыр` | `regex` | `chính_quy` | `regex` | `正規表示式` |
| `saturatus` | `saturating` | `saturatus` | `مشبع` | `sättigend` | `saturado` | `saturant` | `רווי` | `संतृप्त` | `saturante` | `насыщаемое` | `อิ่มตัว` | `bão_hòa` | `饱和` | `飽和` |
| `meus` | `send` | `meus` | `إرسال` | `sender` | `enviar` | `envoi` | `שליחה` | `भेजना` | `envio` | `отправка` | `ส่ง` | `gửi` | `发送` | `發送` |
| `series` | `series` | `series` | `سلسلة` | `reihe` | `serie` | `série` | `סדרה` | `शृंखला` | `série` | `ряд` | `ซีรีส์` | `chuỗi` | `序列` | `序列` |
| `copia` | `set` | `copia` | `مجموعة` | `menge` | `conjunto` | `ensemble` | `קבוצה` | `समुच्चय` | `conjunto` | `множество` | `ชุด` | `tập_hợp` | `集合` | `副本` |
| `signatus` | `signed` | `signatus` | `بإشارة` | `vorzeichenbehaftet` | `signado` | `signé` | `עם_סימן` | `चिह्नित` | `sinalizado` | `знаковый` | `มีเครื่องหมาย` | `có_dấu` | `有符号` | `有號` |
| `sparsa` | `sparse` | `sparsa` | `متفرقة` | `dünnbesetzt` | `disperso` | `creux` | `דליל` | `विरल` | `esparso` | `разреженное` | `กระจัดกระจาย` | `thưa` | `稀疏` | `稀疏` |
| `stack` | `stack` | `stack` | `مكدس` | `stapel` | `pila` | `pile` | `מחסנית` | `स्टैक` | `pilha` | `стек` | `สแตก` | `ngăn_xếp` | `栈` | `堆疊` |
| `textus` | `string` | `textus` | `نص` | `text` | `texto` | `chaîne` | `מחרוזת` | `पाठ` | `texto` | `текст` | `ข้อความ` | `văn_bản` | `文本` | `文字` |
| `tensor` | `tensor` | `tensor` | `موتر` | `tensor` | `tensor` | `tenseur` | `טנזור` | `टेंसर` | `tensor` | `тензор` | `เทนเซอร์` | `ten_xo` | `张量` | `張量` |
| `trapped` | `trapped` | `interceptum` | `محتجز` | `abgefangen` | `atrapado` | `piégé` | `לכוד` | `फँसा` | `interceptado` | `перехваченное` | `ติดกับดัก` | `mắc_bẫy` | `被困` | `受困` |
| `exactus` | `trapping` | `exactus` | `دقيق` | `abfangend` | `exacto` | `strict` | `לוכד` | `सटीक` | `exato` | `строгое` | `แม่นยำ` | `chính_xác` | `精确` | `精確` |
| `ignotum` | `unknown` | `ignotum` | `مجهول` | `unbekannt` | `desconocido` | `inconnu` | `לא_ידוע` | `अज्ञात` | `desconhecido` | `неизвестное` | `ไม่รู้` | `chưa_biết` | `未知` | `未知` |
| `insignatus` | `unsigned` | `insignatus` | `بلا_إشارة` | `vorzeichenlos` | `sin_signo` | `non_signé` | `ללא_סימן` | `अचिह्नित` | `sem_sinal` | `беззнаковый` | `ไม่มีเครื่องหมาย` | `không_dấu` | `无符号` | `無號` |
| `valor` | `value` | `valor` | `قيمة` | `wert` | `valor` | `valeur` | `ערך` | `मान` | `valor` | `значение` | `ค่า` | `giá_trị` | `动态值` | `值` |
| `vector` | `vector` | `vector` | `متجه` | `vektor` | `vector` | `vecteur` | `וקטור` | `सदिश` | `vetor` | `вектор` | `เวกเตอร์` | `vectơ` | `向量` | `向量` |
| `vacuum` | `void` | `vacuum` | `فراغ` | `leere` | `vacío` | `néant` | `ריק_טיפוס` | `रिक्त` | `vazio` | `пустота` | `เปล่า` | `trống` | `无值` | `空值` |
| `verba` | `words` | `verba` | `كلمات` | `wörter` | `palabras` | `mots` | `מילים` | `शब्द` | `palavras` | `слова` | `คำ` | `từ_máy` | `词` | `詞` |
| `involuta` | `wrap` | `involuta` | `التفاف_الحافة` | `umlaufend` | `envuelto` | `cyclique` | `עטוף_קצה` | `किनारा_लपेट` | `envoltório` | `обертка` | `วนขอบ` | `vòng_biên` | `环绕` | `環繞` |
| `modulus` | `wrapping_ty` | `modulus_t` | `نوع_حلقة` | `modultyp` | `cíclico` | `modulo` | `טיפוס_עטיפה` | `मॉड्यूल_टाइप` | `modular` | `модульное` | `ค่ามอดุลัส` | `môđun_kiểu` | `模数类型` | `模數类型` |

## Intrinsics

| Identity | English | Latin | ar | de | es | fr | he | hi | pt-BR | ru | th-TH | vi | zh-Hans | zh-Hant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `above` | `above` |  | `above` | `above` | `above` | `above` | `מעל` | `above` | `above` | `above` | `above` | `above` | `above` | `above` |
| `aboveeq` | `aboveeq` |  | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `מעל_או_שווה` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` | `aboveeq` |
| `abs` | `abs` |  | `abs` | `abs` | `abs` | `abs` | `ערך_מוחלט` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` | `abs` |
| `acos` | `acos` |  | `acos` | `acos` | `acos` | `acos` | `ארקקוסינוס` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` | `acos` |
| `acosh` | `acosh` |  | `acosh` | `acosh` | `acosh` | `acosh` | `ארקקוסינוס_היפרבולי` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` | `acosh` |
| `adde` | `add` |  | `أضف` | `addiere` | `añadir` | `ajouter` | `הוסף` | `जोड़ो` | `adicione` | `добавь` | `เพิ่ม` | `thêm` | `添加` | `新增` |
| `addita` | `added` |  | `مضاف` | `addiert` | `añadido` | `ajouté` | `נוסף` | `जोड़ा` | `somado` | `прибавленный` | `เพิ่มแล้ว` | `đã_thêm` | `已添加` | `已新增` |
| `addita_bias` | `added_bias` |  | `مضاف_الانحياز` | `biasaddiert` | `sesgado` | `biaisé` | `נוסף_הטיה` | `बायस_जोड़ा` | `enviesado` | `смещенный` | `เพิ่มไบแอส` | `đã_thêm_độ_lệch` | `加偏置` | `加偏置` |
| `omnia` | `all` |  | `الكل` | `alle` | `todos` | `tous` | `הכל` | `सभी` | `todos` | `все` | `ทั้งหมด` | `tất_cả` | `全部` | `全部` |
| `quilibet` | `any` |  | `أي` | `irgendein` | `alguno` | `existe` | `כלשהו` | `कोई` | `algum` | `любой` | `ใดก็ได้` | `bất_kỳ` | `任一` | `任一` |
| `appende` | `append` |  | `ألحق` | `anhängen` | `agregar` | `annexer` | `הוסף_בסוף` | `पीछे_जोड़ो` | `anexe` | `допиши` | `ต่อท้าย` | `nối_đuôi` | `追加` | `附加` |
| `applica` | `apply` |  | `طبق` | `anwenden` | `aplicar` | `appliquer` | `החל` | `लगाओ` | `aplique` | `примени` | `ประยุกต์` | `áp_dụng` | `应用` | `套用` |
| `approximata` | `approx` |  | `مقارب` | `ungefähr` | `aproximado` | `approché` | `בקירוב` | `सन्निकट` | `aproximado` | `приближенно` | `ประมาณ` | `xấp_xỉ` | `近似` | `近似` |
| `argmaxima` | `argmax` |  | `فهرس_الأكبر` | `argmax` | `argmáx` | `argmax` | `מיקום_מקסימום` | `argmax` | `argmáx` | `аргмакс` | `ดัชนีค่าสูงสุด` | `argmax` | `最大值索引` | `最大值索引` |
| `argminima` | `argmin` |  | `فهرس_الأصغر` | `argmin` | `argmín` | `argmin` | `מיקום_מינימום` | `argmin` | `argmín` | `аргмин` | `ดัชนีค่าต่ําสุด` | `argmin` | `最小值索引` | `最小值索引` |
| `argsort` | `argsort` | `argsort` | `argsort` | `argsort` | `argsort` | `argsort` | `מיון_אינדקסים` | `argsort` | `argsort` | `argsort` | `argsort` | `argsort` | `argsort` | `argsort` |
| `ascii` | `ascii` |  | `آسكي` | `asciizeichen` | `esascii` | `estascii` | `אסקי` | `अस्की` | `éascii` | `аски` | `แอสกี` | `mãascii` | `阿斯基` | `阿斯基` |
| `asin` | `asin` |  | `asin` | `asin` | `asin` | `asin` | `ארקסינוס` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` | `asin` |
| `asinh` | `asinh` |  | `asinh` | `asinh` | `asinh` | `asinh` | `ארקסינוס_היפרבולי` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` | `asinh` |
| `apud` | `at` |  | `عند` | `bei` | `en` | `à` | `במיקום` | `पर` | `em` | `элемент` | `ที่` | `tại` | `在` | `在` |
| `maxime` | `at_least` |  | `على_الأقل` | `mindestens` | `al_menos` | `minorer` | `לפחות` | `कम_से_कम` | `pelo_menos` | `не_менее` | `อย่างน้อย` | `ít_nhất` | `至少` | `至少` |
| `minime` | `at_most` |  | `على_الأكثر` | `höchstens` | `como_máximo` | `majorer` | `לכל_היותר` | `अधिक_से_अधिक` | `no_máximo` | `не_более` | `อย่างมาก` | `nhiều_nhất` | `至多` | `至多` |
| `atan` | `atan` |  | `atan` | `atan` | `atan` | `atan` | `ארקטנגנס` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` | `atan` |
| `atan2` | `atan2` |  | `atan2` | `atan2` | `atan2` | `atan2` | `ארקטנגנס2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` | `atan2` |
| `atanh` | `atanh` |  | `atanh` | `atanh` | `atanh` | `atanh` | `ארקטנגנס_היפרבולי` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` | `atanh` |
| `attention` | `attention` |  | `attention` | `attention` | `attention` | `attention` | `קשב` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` | `attention` |
| `below` | `below` |  | `below` | `below` | `below` | `below` | `מתחת` | `below` | `below` | `below` | `below` | `below` | `below` | `below` |
| `beloweq` | `beloweq` |  | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `מתחת_או_שווה` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` | `beloweq` |
| `biseca` | `bisect` | `biseca` | `اقسم_نصفين` | `halbiere` | `bisecar` | `bissecter` | `חפש_מיקום` | `द्विभाजित` | `bissectar` | `разделить_пополам` | `แบ่งครึ่ง` | `chia_đôi` | `二分` | `二分` |
| `coniuncta` | `bit_and` |  | `و_بت` | `bitund` | `conjunción` | `conjoint` | `וגם_ביטים` | `बिट_और` | `conjunção` | `конъюнкция` | `และบิต` | `và_bit` | `按位与` | `位元與` |
| `coniunge` | `bit_and_assign` |  | `و_بت_إسناد` | `bitundsetze` | `conjuntar` | `conjoindre` | `וגם_ביטים_השמה` | `बिट_और_सौंपो` | `conjunte` | `маскируй` | `และบิตกําหนด` | `và_bit_gán` | `按位与赋值` | `位元與指派` |
| `disiuncta` | `bit_or` |  | `أو_بت` | `bitoder` | `disyunción` | `disjoint` | `או_ביטים` | `बिट_या` | `disjunção` | `дизъюнкция` | `หรือบิต` | `hoặc_bit` | `按位或` | `位元或` |
| `disiunge` | `bit_or_assign` |  | `أو_بت_إسناد` | `bitodersetze` | `disyuntar` | `disjoindre` | `או_ביטים_השמה` | `बिट_या_सौंपो` | `disjunte` | `объедини` | `หรือบิตกําหนด` | `hoặc_bit_gán` | `按位或赋值` | `位元或指派` |
| `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` | `bswap` |
| `prospectus_octetorum` | `bytes` | `octeti` | `بايتات` | `bytes` | `bytes` | `octets` | `בתים` | `बाइट्स` | `bytes` | `байты` | `ไบต์` | `byte` | `字节` | `位元組` |
| `capacitas` | `capacity` | `capacitas` |  |  |  |  |  |  |  |  |  |  |  |  |
| `cbrt` | `cbrt` |  | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `שורש_שלישי` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` | `cbrt` |
| `ceiling` | `ceiling` |  | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `תקרה` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` | `ceiling` |
| `clamp` | `clamp` |  | `clamp` | `clamp` | `clamp` | `clamp` | `הצמד` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` | `clamp` |
| `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` | `clz` |
| `compare_exchange` | `compare_exchange` |  | `قارن_وبدل` | `vergleichstausch` | `comparar_intercambiar` | `comparer_échanger` | `השווה_והחלף` | `तुलना_और_बदलो` | `compare_troque` | `сравни_обменяй` | `เทียบแล้วสลับ` | `so_sánh_và_đổi` | `比较并交换` | `比較並交換` |
| `complementa` | `complement` |  | `كمل` | `komplementiere` | `complementar` | `complémenter` | `השלם` | `पूरक_करो` | `complemente` | `инвертируй` | `กลับบิต` | `bù` | `取补` | `取補` |
| `complementata` | `complemented` |  | `مكمل` | `komplementiert` | `complementado` | `complémenté` | `משלים` | `पूरक` | `complementado` | `инвертированный` | `กลับบิตแล้ว` | `đã_bù` | `已取补` | `已取補` |
| `conj` | `conj` |  | `conj` | `conj` | `conj` | `conj` | `צמוד` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` | `conj` |
| `continet` | `contains` |  | `يحتوي` | `enthält` | `contiene` | `contient` | `מכיל` | `शामिल` | `contém` | `содержит` | `ประกอบด้วย` | `chứa` | `包含` | `包含` |
| `control` | `control` |  | `تحكم` | `steuerzeichen` | `escontrol` | `contrôle` | `בקרה` | `नियंत्रण` | `controle` | `управляющий` | `ควบคุม` | `điềukhiển` | `控制` | `控制` |
| `cos` | `cos` |  | `cos` | `cos` | `cos` | `cos` | `קוסינוס` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` | `cos` |
| `cosh` | `cosh` |  | `cosh` | `cosh` | `cosh` | `cosh` | `קוסינוס_היפרבולי` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` | `cosh` |
| `count_nonzero` | `count_nonzero` |  | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` | `count_nonzero` |
| `crea` | `create` |  | `أنشئ` | `erstelle` | `crear` | `créer` | `צור` | `बनाओ` | `crie` | `создай` | `สร้าง` | `tạo` | `创建` | `建立` |
| `cross` | `cross` |  | `cross` | `cross` | `cross` | `cross` | `מכפלה_וקטורית` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` | `cross` |
| `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` | `cross_entropy` |
| `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` | `ctz` |
| `cumulata` | `cumulate` |  | `تراكمي` | `kumuliere` | `acumular` | `cumulé` | `צבור` | `संचयी` | `acumule` | `накопленный` | `สะสม` | `tích_lũy` | `累积` | `累積` |
| `dele` | `delete` |  | `امسح` | `lösche` | `eliminar` | `supprimer` | `מחק` | `मिटाओ` | `remova` | `удали` | `ลบ` | `xóa` | `删除` | `刪除` |
| `densata` | `densify` |  | `كثف` | `verdichte` | `densificar` | `densifier` | `הצפף` | `घना_करो` | `densifique` | `уплотни` | `ทําให้หนาแน่น` | `làm_đặc` | `稠密化` | `稠密化` |
| `determinans` | `det` | `determinans` |  |  |  |  |  |  |  |  |  |  |  |  |
| `detach` | `detach` | `detach` | `detach` | `detach` | `detach` | `detach` | `נתק` | `detach` | `detach` | `detach` | `detach` | `detach` | `detach` | `detach` |
| `differentia` | `difference` |  | `الفرق` | `differenz` | `diferencia` | `différence` | `הפרש` | `अंतर` | `diferença` | `разность` | `ผลต่าง` | `hiệu` | `差集` | `差集` |
| `symmetrica` | `difference_symmetric` |  | `الفرق_المتماثل` | `symdifferenz` | `simétrica` | `symétrique` | `הפרש_סימטרי` | `सममित_अंतर` | `simétrica` | `симметричная` | `ผลต่างสมมาตร` | `hiệu_đối_xứng` | `对称差集` | `對稱差集` |
| `digit` | `digit` |  | `رقم` | `ziffer` | `esdígito` | `chiffre` | `ספרה` | `अंक` | `dígito` | `цифра` | `เลข` | `chữsố` | `数字` | `數字` |
| `divida` | `divide` |  | `اقسم` | `dividiere` | `dividir` | `diviser` | `חלק` | `भाग_दो` | `dividir` | `раздели` | `หาร` | `chia` | `除以` | `除以` |
| `divisa` | `divided` |  | `مقسوم` | `dividiert` | `dividido` | `divisé` | `מחולק` | `विभाजित` | `dividido` | `деленный` | `หารแล้ว` | `đã_chia` | `已除以` | `已除以` |
| `dot` | `dot` |  | `dot` | `dot` | `dot` | `dot` | `מכפלה_פנימית` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` | `dot` |
| `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `מכפלה_פנימית4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` | `dot4` |
| `exhauri` | `drain` |  | `استنزف` | `leere` | `vaciar` | `vider` | `רוקן` | `खाली_करो` | `drene` | `исчерпай` | `ระบาย` | `xả_hết` | `耗尽` | `耗盡` |
| `omissa` | `drop` |  | `أسقط` | `verwerfe` | `omitir` | `omettre` | `השמט` | `आरंभ_छोड़ो` | `descarte` | `отбрось` | `ข้าม` | `bỏ_qua` | `丢弃` | `捨棄` |
| `limes` | `edge` |  | `حافة` | `kante` | `borde` | `bord` | `קצה` | `किनारा` | `borda` | `граница` | `ขอบ` | `biên` | `边界` | `邊界` |
| `terminus` | `end` |  | `النهاية` | `ende` | `fin` | `fin` | `סיום` | `अंत` | `fim` | `конец` | `สิ้นสุด` | `kết_thúc` | `结束` | `結束` |
| `finis` | `ends_with` |  | `ينتهي_ب` | `endetmit` | `termina` | `finit` | `מסתיים_ב` | `पर_समाप्त` | `termina` | `кончается` | `ลงท้ายด้วย` | `kết_thúc_bằng` | `结尾是` | `結尾是` |
| `eq` | `eq` |  | `eq` | `eq` | `eq` | `eq` | `שווה` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` | `eq` |
| `munita` | `escape` |  | `تهريب` | `maskiere` | `escapar` | `échapper` | `ברח` | `एस्केप` | `escape` | `экранируй` | `เอสเคป` | `thoát_ký_tự` | `转义` | `跳脫` |
| `exchange` | `exchange` |  | `بدل` | `tausche` | `intercambiar` | `échanger` | `החלף_ערך` | `अदलाबदली` | `troque` | `обменяй` | `สลับ` | `đổi` | `交换` | `交換` |
| `exp` | `exp` |  | `exp` | `exp` | `exp` | `exp` | `אקספוננט` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` | `exp` |
| `exp2` | `exp2` |  | `exp2` | `exp2` | `exp2` | `exp2` | `אקספוננט2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` | `exp2` |
| `expande` | `expanded` |  | `وسع` | `erweitert` | `expandido` | `étendu` | `מורחב` | `फैलाओ` | `expandido` | `расширенный` | `ขยายมุมมอง` | `mở_rộng` | `扩展` | `擴展` |
| `expm1` | `expm1` |  | `expm1` | `expm1` | `expm1` | `expm1` | `אקספוננט_פחות1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` | `expm1` |
| `extende` | `extend` |  | `ألحق_الكل` | `erweitere` | `extender` | `étendre` | `הרחב` | `पीछे_मिलाओ` | `estenda` | `расширь` | `ขยาย` | `nối_dài` | `扩展` | `擴展` |
| `reple` | `fill` |  | `املأ` | `fülle` | `llenar` | `remplir` | `מלא` | `भरो` | `preencha` | `заполни` | `เติม` | `điền` | `填充` | `填充` |
| `filtrata` | `filter` |  | `رشح` | `filtere` | `filtrar` | `filtrer` | `סנן` | `छानो` | `filtre` | `фильтруй` | `กรอง` | `lọc` | `过滤` | `過濾` |
| `inventa` | `find` |  | `ابحث` | `finde` | `encontrar` | `trouver` | `מצא` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `reperi` | `find` | `reperi` | `ابحث` | `finde` | `encontrar` | `trouver` | `מצא` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `reperta` | `find` |  | `ابحث` | `finde` | `encontrar` | `trouver` | `מצא` | `खोज` | `encontre` | `найди` | `ค้นหา` | `tìm` | `查找` | `尋找` |
| `collecta` | `find_all` |  | `ابحث_عن_الكل` | `findealle` | `recolectar` | `collecter` | `מצא_הכל` | `सभी_खोज` | `colete` | `собери` | `ค้นหาทั้งหมด` | `tìm_tất_cả` | `查找全部` | `尋找全部` |
| `fini` | `finish` |  | `أنهي` | `beende` | `finalizar` | `terminer` | `סיים` | `समाप्त_करो` | `finalize` | `заверши` | `จบ` | `kết_thúc` | `结束` | `結束` |
| `finite` | `finite` |  | `محدود` | `endlich` | `finito` | `fini` | `סופי` | `परिमित` | `finito` | `конечное` | `จํากัด` | `huuhan` | `有限` | `有限` |
| `primus` | `first` |  | `الأول` | `erstes` | `primero` | `premier` | `איבר_ראשון` | `पहला` | `primeiro` | `первый` | `ตัวแรก` | `đầu_tiên` | `第一个` | `第一個` |
| `flatten` | `flatten` |  | `flatten` | `flatten` | `flatten` | `flatten` | `שטח` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` | `flatten` |
| `alterna` | `flip` |  | `اقلب` | `kippe` | `voltear` | `basculer` | `הפוך_ביטים` | `पलटो` | `alterne` | `переключи` | `พลิกค่า` | `lật` | `翻转` | `翻轉` |
| `alternata` | `flipped` |  | `مقلوب` | `gekippt` | `volteado` | `basculé` | `ביטים_הפוכים` | `पलटा` | `alternado` | `переключенный` | `พลิกแล้ว` | `đã_lật` | `已翻转` | `已翻轉` |
| `floor` | `floor` |  | `floor` | `floor` | `floor` | `floor` | `רצפה` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` | `floor` |
| `fma` | `fma` |  | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` | `fma` |
| `gather` | `gather` |  | `gather` | `gather` | `gather` | `gather` | `אסוף` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` | `gather` |
| `gelu` | `gelu` |  | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` | `gelu` |
| `accipe` | `get` |  | `اجلب` | `hole` | `obtener` | `obtenir` | `קבל` | `पाओ` | `obtenha` | `получи` | `ดึง` | `lấy` | `获取` | `取得` |
| `maior` | `greater` |  | `أكبر` | `größer` | `mayor` | `supérieur` | `גדול_מ` | `बड़ा` | `superior` | `больше` | `มากกว่า` | `lớn_hơn` | `大于` | `大於` |
| `coetus` | `group` |  | `مجموعة` | `gruppe` | `agrupar` | `groupe` | `קבוצה_התאמות` | `समूह` | `grupo` | `группа` | `กลุ่ม` | `nhóm` | `分组` | `分組` |
| `habet` | `has` |  | `يملك` | `hat` | `tiene` | `possède` | `יש` | `उपस्थित` | `possui` | `имеет` | `มีอยู่` | `có` | `含有` | `含有` |
| `hypot` | `hypot` |  | `hypot` | `hypot` | `hypot` | `hypot` | `יתר` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` | `hypot` |
| `indices` | `indices` | `indices` |  |  |  |  |  |  |  |  |  |  |  |  |
| `infinite` | `infinite` |  | `لانهائي` | `unendlich` | `infinito` | `infini` | `אינסופי` | `अनंत` | `infinito` | `бесконечное` | `อนันต์` | `vohan` | `无穷` | `無窮` |
| `insere` | `insert` | `insere` | `أدرج` | `einschieben` | `insertar` | `insérer` | `הכנס` | `जोड़ें` | `inserir` | `вставить` | `แทรก` | `chèn` | `插入` | `插入` |
| `inter` | `intersect` |  | `تقاطع` | `schneide` | `intersecar` | `croiser` | `חתוך` | `प्रतिच्छेद` | `interseccione` | `пересеки` | `ตัดกัน` | `giao_với` | `相交` | `相交` |
| `intersectio` | `intersection` |  | `التقاطع` | `schnittmenge` | `intersección` | `intersection` | `חיתוך` | `प्रतिच्छेदन` | `interseção` | `пересечение` | `ส่วนตัด` | `giao` | `交集` | `交集` |
| `inversa` | `invert` |  | `معكوس` | `invertiert` | `inverso` | `inversé` | `הפוך_ערך` | `व्युत्क्रम` | `invertido` | `обратный` | `ผกผัน` | `nghịch_đảo` | `求逆` | `求逆` |
| `vacua` | `is_empty` |  | `فارغ` | `istleer` | `vacío` | `vide` | `האם_ריק` | `रिक्त` | `vazio` | `пусто` | `ว่าง` | `rỗng` | `为空` | `為空` |
| `inanis` | `isempty` | `inanis` | `أفارغ` | `leerprüfen` | `estavacia` | `estvide` | `האם_ריק_מחסנית` | `खालीहै` | `estavazia` | `пустали` | `ว่างไหม` | `rỗngkhông` | `判空` | `判空` |
| `cursor` | `iterator` |  | `مؤشر` | `iterator` | `iterador` | `itérateur` | `איטרטור` | `कर्सर` | `iterador` | `итератор` | `ตัวชี้` | `bộ_lặp` | `游标` | `游標` |
| `conglutina` | `join` | `conglutina` | `اضمم` | `verbinde` | `une` | `joins` | `חבר` | `एकसाथ_जोड़ो` | `junte` | `соедини` | `เชื่อม` | `nối` | `连接` | `連接` |
| `claves` | `keys` |  | `المفاتيح` | `schlüssel` | `llaves` | `clés` | `מפתחות` | `कुंजियाँ` | `chaves` | `ключи` | `คีย์` | `khóa` | `键列表` | `鍵列表` |
| `ultimus` | `last` |  | `الأخير` | `letztes` | `último` | `dernier` | `איבר_אחרון` | `अंतिम` | `último` | `последний` | `ตัวสุดท้าย` | `cuối_cùng` | `最后一个` | `最後一個` |
| `layer_norm` | `layer_norm` |  | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` | `layer_norm` |
| `ldexp` | `ldexp` |  | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` | `ldexp` |
| `longitudo` | `length` |  | `طول` | `länge` | `longitud` | `longueur` | `אורך` | `लंबाई` | `comprimento` | `длина` | `ความยาว` | `độ_dài` | `长度` | `長度` |
| `lerp` | `lerp` |  | `lerp` | `lerp` | `lerp` | `lerp` | `אינטרפולציה` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` | `lerp` |
| `minor` | `less` |  | `أصغر` | `kleiner` | `menor` | `inférieur` | `קטן_מ` | `छोटा` | `inferior` | `меньше` | `น้อยกว่า` | `nhỏ_hơn` | `小于` | `小於` |
| `letter` | `letter` |  | `حرف` | `buchstabe` | `esletra` | `lettre` | `אות` | `अक्षर` | `letra` | `буква` | `อักษร` | `chữcái` | `字母` | `字母` |
| `ln` | `ln` |  | `ln` | `ln` | `ln` | `ln` | `לוג_טבעי` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` | `ln` |
| `load` | `load` |  | `حمل` | `lade` | `cargar` | `charger` | `טען` | `लोड` | `carregue` | `загрузи` | `โหลด` | `nạp` | `加载` | `載入` |
| `log10` | `log10` |  | `log10` | `log10` | `log10` | `log10` | `לוג_עשר` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` | `log10` |
| `log1p` | `log1p` |  | `log1p` | `log1p` | `log1p` | `log1p` | `לוג_פלוס1` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` | `log1p` |
| `log2` | `log2` |  | `log2` | `log2` | `log2` | `log2` | `לוג2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` | `log2` |
| `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `לוג_סכום_אקספ` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` | `logsumexp` |
| `lower` | `lower` |  | `سفلى` | `kleinbuchstabe` | `esminúscula` | `minuscule` | `קטן` | `छोटा` | `minúsculo` | `строчная` | `พิมพ์เล็ก` | `viếtthường` | `小写` | `小寫` |
| `minuscula` | `lowercase` |  | `أحرف_صغيرة` | `kleinschrift` | `minúsculas` | `minuscules` | `לאותיות_קטנות` | `छोटे_अक्षर` | `minúsculas` | `строчные` | `ตัวพิมพ์เล็ก` | `chữ_thường` | `小写` | `小寫` |
| `mappata` | `map` |  | `حول` | `abbilden` | `mapear` | `mapper` | `מפה_ערכים` | `रूपांतरित` | `mapeie` | `отобрази` | `แปลง` | `ánh_xạ` | `变换` | `變換` |
| `consentit` | `matches` |  | `يطابق` | `passt` | `coincide` | `correspond` | `תואם` | `मेल_खाता_है` | `corresponde` | `совпадает` | `ตรงกับ` | `khớp` | `匹配` | `比對` |
| `materialize` | `materialize` |  | `materialize` | `materialize` | `materialize` | `materialize` | `התממש` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` | `materialize` |
| `matmul` | `matmul` |  | `matmul` | `matmul` | `matmul` | `matmul` | `כפל_מטריצות` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` | `matmul` |
| `maxima` | `max` |  | `قيمة_العظمى` | `max` | `máximo` | `max` | `מקסימום` | `अधिकतम_अक्ष` | `máx` | `макс` | `ค่าสูงสุด_แกน` | `lớn_nhất_theo_trục` | `最大轴` | `最大軸` |
| `maximus` | `maximum` |  | `الأقصى` | `maximum` | `máxima` | `maximum` | `המקסימום` | `अधिकतम` | `máximo` | `максимум` | `สูงสุด` | `lớn_nhất` | `最大值` | `最大值` |
| `mean` | `mean` |  | `mean` | `mean` | `mean` | `mean` | `ממוצע` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` | `mean` |
| `minima` | `min` |  | `قيمة_الصغرى` | `min` | `mínimo` | `min` | `מינימום` | `न्यूनतम_अक्ष` | `mín` | `мин` | `ค่าต่ําสุด_แกน` | `nhỏ_nhất_theo_trục` | `最小轴` | `最小軸` |
| `minimus` | `minimum` |  | `الأدنى` | `minimum` | `mínima` | `minimum` | `המינימום` | `न्यूनतम` | `mínimo` | `минимум` | `ต่ําสุด` | `nhỏ_nhất` | `最小值` | `最小值` |
| `modulata` | `modulo` |  | `الباقي` | `modulo` | `módulo` | `modulo` | `שארית` | `शेषफल` | `módulo` | `остаток` | `มอดูโล` | `chia_lấy_dư` | `取模` | `取餘` |
| `modula` | `modulo_assign` |  | `أسند_الباقي` | `modulosetze` | `modular` | `moduler` | `שארית_השמה` | `शेषफल_सौंपो` | `module` | `модулируй` | `มอดูโลกําหนด` | `chia_lấy_dư_gán` | `取模赋值` | `取餘指派` |
| `multiplicata` | `multiplied` |  | `مضروب` | `multipliziert` | `multiplicado` | `multiplié` | `מוכפל` | `गुणित` | `multiplicado` | `умноженный` | `คูณแล้ว` | `đã_nhân` | `已乘以` | `已乘以` |
| `multiplica` | `multiply` |  | `اضرب` | `multipliziere` | `multiplicar` | `multiplier` | `הכפל` | `गुणा_करो` | `multiplicar` | `умножь` | `คูณ` | `nhân` | `乘以` | `乘以` |
| `nominatus` | `named` |  | `مسماة` | `benannt` | `nombrado` | `nommé` | `בעל_שם` | `नामित` | `nomeado` | `именованная` | `กลุ่มชื่อ` | `đặt_tên` | `命名分组` | `命名分組` |
| `nan` | `nan` |  | `nan` | `nan` | `nan` | `nan` | `לא_מספר` | `nan` | `nan` | `нечисло` | `nan` | `nan` | `nan` | `nan` |
| `nega` | `negate` |  | `اعكس_الإشارة` | `negiere` | `negar` | `opposer` | `שנה_סימן` | `चिह्न_पलटो` | `negue` | `отрицай` | `กลับเครื่องหมาย` | `đổi_dấu` | `取负` | `取負` |
| `negativa` | `negated` |  | `معكوس_الإشارة` | `negiert` | `negado` | `opposé` | `עם_סימן_הפוך` | `चिह्न_पलटा` | `negado` | `отрицательный` | `กลับเครื่องหมายแล้ว` | `đã_đổi_dấu` | `已取负` | `已取負` |
| `neq` | `neq` |  | `neq` | `neq` | `neq` | `neq` | `לא_שווה` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` | `neq` |
| `norm` | `norm` |  | `norm` | `norm` | `norm` | `norm` | `נורמה` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` | `norm` |
| `normalize` | `normalize` |  | `normalize` | `normalize` | `normalize` | `normalize` | `נרמל` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` | `normalize` |
| `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` | `ones` |
| `ordinalis` | `ordinal` | `ordinalis` |  |  |  |  |  |  |  |  |  |  |  |  |
| `inspice` | `peek` | `inspice` | `استطلع` | `spitze` | `mirar` | `consulter` | `הבט` | `झाँको` | `espiar` | `подглядеть` | `ดูยอด` | `xemđỉnh` | `查看堆顶` | `查看堆頂` |
| `permute` | `permute` | `permuta` | `permute` | `permute` | `permute` | `permute` | `סדר_מחדש` | `permute` | `permute` | `permute` | `permute` | `permute` | `permute` | `permute` |
| `exime` | `pop` | `exime` | `اسحب` | `entnehmen` | `sacar` | `retirer` | `שלוף` | `निकालो` | `desempilhar` | `извлечь` | `เอาออก` | `lấyra` | `弹出` | `彈出` |
| `positio` | `position` | `positio` | `موضع` | `position` | `posición` | `position` | `מיקום` | `स्थान` | `posição` | `позиция` | `ตําแหน่ง` | `vị_trí` | `位置` | `位置` |
| `power` | `power` |  | `power` | `power` | `power` | `power` | `חזקה` | `power` | `power` | `power` | `power` | `power` | `power` | `power` |
| `inice` | `push` | `inice` | `ادفع` | `hinzufügen` | `empujar` | `empiler` | `דחוף` | `डालो` | `empilhar` | `добавить` | `ดัน` | `đẩy` | `推入` | `推入` |
| `pone` | `put` |  | `ضع` | `einfügen` | `poner` | `placer` | `שים` | `रखो` | `insira` | `положи` | `ใส่` | `đặt` | `放入` | `放入` |
| `rank` | `rank` |  | `rank` | `rank` | `rank` | `rank` | `דרגה` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` | `rank` |
| `reducta` | `reduce` |  | `اختزل` | `reduziere` | `reducir` | `réduire` | `צמצם` | `समेटो` | `reduza` | `свертка` | `ลดรูป` | `rút_gọn` | `归约` | `歸約` |
| `relu` | `relu` |  | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` | `relu` |
| `decapita` | `remove_first` |  | `احذف_الأول` | `entferneerstes` | `desencolar` | `défiler` | `הסר_ראשון` | `पहला_हटाओ` | `desenfileire` | `отсеки` | `ลบตัวแรก` | `bỏ_đầu` | `移除首项` | `移除首項` |
| `detrahe` | `remove_last` |  | `احذف_الأخير` | `entferneletztes` | `extraer` | `dépiler` | `הסר_אחרון` | `अंतिम_हटाओ` | `desempilhe` | `извлеки` | `ลบตัวท้าย` | `bỏ_cuối` | `移除末项` | `移除末項` |
| `muta` | `replace` |  | `استبدل` | `ersetze` | `reemplazar` | `remplacer` | `החלף_טקסט` | `बदलो` | `substitua` | `замени` | `แทนที่` | `thay` | `替换` | `替換` |
| `reshape` | `reshape` |  | `reshape` | `reshape` | `reshape` | `reshape` | `שנה_צורה` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` | `reshape` |
| `inverte` | `reverse` |  | `اعكس` | `umkehren` | `invertir` | `inverser` | `הפוך_סדר` | `उलटो` | `inverta` | `переверни` | `กลับลําดับ` | `đảo` | `反转` | `反轉` |
| `rms_norm` | `rms_norm` |  | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` | `rms_norm` |
| `rope` | `rope` |  | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` | `rope` |
| `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` | `rotl` |
| `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` | `rotr` |
| `round` | `round` |  | `round` | `round` | `round` | `round` | `עגל` | `round` | `round` | `round` | `round` | `round` | `round` | `round` |
| `routed` | `routed` | `routed` |  |  |  |  |  |  |  |  |  |  |  |  |
| `rsqrt` | `rsqrt` |  | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `שורש_הופכי` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` | `rsqrt` |
| `scaled` | `scaled` | `scaled` | `scaled` | `scaled` | `scaled` | `scaled` | `ממוסגר` | `scaled` | `scaled` | `scaled` | `scaled` | `scaled` | `scaled` | `scaled` |
| `scatter` | `scatter` |  | `بعثر` | `verteile` | `dispersar` | `disperser` | `פזר_למיקומים` | `बिखेरें` | `disperse` | `рассей` | `กระจาย` | `phân_tán` | `散布` | `散佈` |
| `ponde` | `set` |  | `اضبط` | `setze` | `fijar` | `affecter` | `קבע` | `निर्धारित_करो` | `defina` | `установи` | `กําหนด` | `thiết_lập` | `设置` | `設定` |
| `shape` | `shape` |  | `shape` | `shape` | `shape` | `shape` | `צורה` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` | `shape` |
| `disloco` | `shift` |  | `أزح` | `verschiebe` | `desplazar` | `décaler` | `הזז` | `खिसकाओ` | `desloque` | `сдвиг` | `เลื่อน` | `dịch` | `平移` | `平移` |
| `sinistra` | `shift_left` |  | `أزح_يسارا` | `linksschiebe` | `desplazar_izq` | `décaler_gauche` | `הזז_שמאלה` | `बाएँ_सरकाओ` | `desloque_esq` | `сдвинь_влево` | `เลื่อนซ้าย` | `dịch_trái` | `左移` | `左移` |
| `dextra` | `shift_right` |  | `أزح_يمينا` | `rechtsschiebe` | `desplazar_der` | `décaler_droite` | `הזז_ימינה` | `दाएँ_सरकाओ` | `desloque_dir` | `сдвинь_вправо` | `เลื่อนขวา` | `dịch_phải` | `右移` | `右移` |
| `sinistrata` | `shifted_left` |  | `مزاح_يسارا` | `linksgeschoben` | `desplazado_izq` | `décalé_gauche` | `מוזז_שמאלה` | `बाएँ_सरकाया` | `deslocado_esq` | `сдвинут_влево` | `เลื่อนซ้ายแล้ว` | `đã_dịch_trái` | `已左移` | `已左移` |
| `dextrata` | `shifted_right` |  | `مزاح_يمينا` | `rechtsgeschoben` | `desplazado_der` | `décalé_droite` | `מוזז_ימינה` | `दाएँ_सरकाया` | `deslocado_dir` | `сдвинут_вправо` | `เลื่อนขวาแล้ว` | `đã_dịch_phải` | `已右移` | `已右移` |
| `sigmoid` | `sigmoid` |  | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `סיגמואיד` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` | `sigmoid` |
| `sign` | `sign` |  | `sign` | `sign` | `sign` | `sign` | `סימן` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` | `sign` |
| `silu` | `silu` |  | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` | `silu` |
| `sin` | `sin` |  | `sin` | `sin` | `sin` | `sin` | `סינוס` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` | `sin` |
| `sincos` | `sincos` | `sincos` | `sincos` | `sincos` | `sincos` | `sincos` | `סינוס_קוסינוס` | `sincos` | `sincos` | `sincos` | `sincos` | `sincos` | `sincos` | `sincos` |
| `sinh` | `sinh` |  | `sinh` | `sinh` | `sinh` | `sinh` | `סינוס_היפרבולי` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` | `sinh` |
| `immerge` | `sink` |  | `اغمر` | `senke` | `volcar` | `verser` | `הטבע` | `डुबो` | `deposite` | `влей` | `จม` | `chìm` | `浸入` | `浸入` |
| `sectio` | `slice` |  | `شريحة` | `ausschnitt` | `rebanada` | `tranche` | `פרוסה` | `टुकड़ा` | `fatie` | `срез` | `ตัดช่วง` | `cắt` | `切片` | `切片` |
| `softmax` | `softmax` |  | `softmax` | `softmax` | `softmax` | `softmax` | `סופטמקס` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` | `softmax` |
| `ordina` | `sort` |  | `رتب` | `sortiere` | `ordenar` | `trier` | `מיין_במקום` | `क्रमबद्ध_करो` | `ordene` | `сортируй` | `เรียง` | `sắp_xếp` | `排序` | `排序` |
| `ordinata` | `sorted` |  | `مرتب` | `sortiert` | `ordenado` | `trié` | `ממוין` | `क्रमबद्ध` | `ordenado` | `отсортированный` | `เรียงแล้ว` | `đã_sắp_xếp` | `已排序` | `已排序` |
| `space` | `space` |  | `مسافة` | `leerzeichen` | `esespacio` | `espace` | `רווח` | `रिक्ति` | `espaço` | `пробел` | `ช่องว่าง` | `khoảngtrắng` | `空白` | `空白` |
| `divide` | `split` |  | `افصل` | `teile` | `partir` | `découper` | `פצל` | `बाँटो` | `separe` | `разбей` | `แยก` | `tách` | `分割` | `分割` |
| `sqrt` | `sqrt` |  | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `שורש` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` | `sqrt` |
| `principium` | `start` |  | `البداية` | `anfang` | `inicio` | `début` | `התחלה` | `आरंभ` | `início` | `начало` | `เริ่มต้น` | `bắt_đầu` | `起始` | `起始` |
| `initium` | `starts_with` |  | `يبدأ_ب` | `beginntmit` | `comienza` | `commence` | `מתחיל_ב` | `से_आरंभ` | `começa` | `начинается` | `ขึ้นต้นด้วย` | `bắt_đầu_bằng` | `开头是` | `開頭是` |
| `store` | `store` |  | `خزن` | `speichere` | `guardar` | `stocker` | `אחסן` | `संचय` | `armazene` | `сохрани` | `เก็บ` | `lưu` | `存储` | `儲存` |
| `subset` | `subset` |  | `subset` | `subset` | `subset` | `subset` | `תת_קבוצה` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` | `subset` |
| `subseteq` | `subseteq` |  | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `תת_קבוצה_או_שווה` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` | `subseteq` |
| `subtrahe` | `subtract` |  | `اطرح` | `subtrahiere` | `restar` | `soustraire` | `חסר` | `घटाओ` | `subtraia` | `вычти` | `ลบออก` | `trừ` | `减去` | `減去` |
| `subtracta` | `subtracted` |  | `مطروح` | `subtrahiert` | `restado` | `soustrait` | `מוחסר` | `घटाया` | `subtraído` | `вычтенный` | `ลบออกแล้ว` | `đã_trừ` | `已减去` | `已減去` |
| `summa` | `sum` |  | `المجموع` | `summe` | `suma` | `somme` | `סכום` | `योग` | `soma` | `сумма` | `ผลรวม` | `tổng` | `求和` | `求和` |
| `supset` | `supset` |  | `supset` | `supset` | `supset` | `supset` | `על_קבוצה` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` | `supset` |
| `supseteq` | `supseteq` |  | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `על_קבוצה_או_שווה` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` | `supseteq` |
| `commuta` | `swap` | `commuta` | `بدّل` | `tauschen` | `permutar` | `permuter` | `החלףמקומות` | `बदलें` | `trocar` | `поменять` | `สับเปลี่ยน` | `hoánđổi` | `对调` | `對調` |
| `prima` | `take` |  | `خذ_الأولى` | `nimm` | `tomar` | `prendre` | `קח` | `पहले_लो` | `tome` | `возьми` | `ส่วนต้น` | `lấy_đầu` | `取前` | `取前` |
| `ultima` | `take_last` |  | `خذ_الأخيرة` | `nimmletzte` | `últimos` | `derniers` | `קח_אחרונים` | `अंतिम_लो` | `últimos` | `последние` | `เอาท้าย` | `lấy_cuối` | `取后` | `取後` |
| `tan` | `tan` |  | `tan` | `tan` | `tan` | `tan` | `טנגנס` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` | `tan` |
| `tanh` | `tanh` |  | `tanh` | `tanh` | `tanh` | `tanh` | `טנגנס_היפרבולי` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` | `tanh` |
| `inventum` | `text` |  | `النص` | `treffer` | `texto` | `texte` | `טקסט_התאמה` | `पाठ` | `trecho` | `текст` | `ข้อความ` | `văn_bản` | `文本` | `文字` |
| `topk` | `topk` | `topk` | `topk` | `topk` | `topk` | `topk` | `ראש_קי` | `topk` | `topk` | `topk` | `topk` | `topk` | `topk` | `topk` |
| `transpose` | `transpose` |  | `transpose` | `transpose` | `transpose` | `transpose` | `העתק_מוחלף` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` | `transpose` |
| `recide` | `trim` |  | `شذب` | `kürze` | `recortar` | `rogner` | `גזור` | `छाँटो` | `apare` | `обрежь` | `ตัดช่องว่าง` | `cắt_khoảng_trắng` | `修剪空白` | `修剪空白` |
| `truncate` | `truncate` |  | `truncate` | `truncate` | `truncate` | `truncate` | `קטוע` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` | `truncate` |
| `unio` | `union` |  | `الاتحاد` | `vereinigung` | `unión` | `réunion` | `איחוד_קבוצות` | `सम्मिलन` | `união` | `объединение` | `ส่วนรวม` | `hợp` | `并集` | `聯集` |
| `union` | `union` |  | `اتحاد` | `vereinigung` | `unión` | `réunion` | `אחד` | `सम्मिलन` | `união` | `объединение` | `ส่วนรวม` | `hợp` | `并集` | `聯集` |
| `upper` | `upper` |  | `عليا` | `großbuchstabe` | `esmayúscula` | `majuscule` | `גדול` | `बड़ा` | `maiúsculo` | `заглавная` | `พิมพ์ใหญ่` | `viếthoa` | `大写` | `大寫` |
| `maiuscula` | `uppercase` |  | `أحرف_كبيرة` | `großschrift` | `mayúsculas` | `majuscules` | `לאותיות_גדולות` | `बड़े_अक्षर` | `maiúsculas` | `прописные` | `ตัวพิมพ์ใหญ่` | `chữ_hoa` | `大写` | `大寫` |
| `valores` | `values` |  | `القيم` | `werte` | `elementos` | `valeurs` | `ערכים` | `मान` | `elementos` | `значения` | `ค่าทั้งหมด` | `giá_trị` | `值列表` | `值列表` |
| `formata` | `view` |  | `عرض_نوعي` | `ansicht` | `vista` | `vue` | `תצוגה` | `प्रकार_दृश्य` | `vista` | `вид` | `มุมมองชนิด` | `khung_nhìn_kiểu` | `类型视图` | `型別檢視` |

## Pack coverage

Counts below show identities absent from each pack section. The blank cells
in the tables identify the affected rows.

| Pack | Keywords | Types | Intrinsics |
| --- | ---: | ---: | ---: |
| `en` | 1 | 0 | 0 |
| `la` | 1 | 0 | 187 |
| `ar` | 5 | 2 | 5 |
| `de` | 5 | 2 | 5 |
| `es` | 5 | 2 | 5 |
| `fr` | 5 | 2 | 5 |
| `he` | 5 | 2 | 5 |
| `hi` | 5 | 2 | 5 |
| `pt-BR` | 5 | 2 | 5 |
| `ru` | 5 | 2 | 5 |
| `th-TH` | 5 | 2 | 5 |
| `vi` | 5 | 2 | 5 |
| `zh-Hans` | 5 | 2 | 5 |
| `zh-Hant` | 5 | 2 | 5 |

Fetch list: https://faberlang.org/agents/index.md
