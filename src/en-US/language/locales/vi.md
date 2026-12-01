+++
title = "Vietnamese reader locale"
section = "locales"
order = 15
sources = [
  "radix/locale/<locale>/pack.toml",
]
# This page is about the vocabulary itself; the reader-span pass would
# otherwise translate the reference it exists to show.
translate_spans = false
+++

**Tiếng Việt** — the `vi` reader pack. Script: Latin (Vietnamese); direction: left-to-right.

| Field | Value |
|---|---|
| **Locale code** | `vi` |
| **Native name** | Tiếng Việt |
| **Script** | Latin (Vietnamese) |
| **Direction** | left-to-right |

Latin script, but not English — the control case. Heavy diacritics stress NFKC equivalence, and multi-word keywords join with underscores (`bắt_đầu`).

## English ↔ Vietnamese {#mapping}

Generated from the packs; read a row across to translate one term. The Latin column is the pack key, which keys the [keyword reference](/language/locales/keywords.html).

### Keywords {#keywords}

```text locale=la
| English         Latin        Tiếng Việt
| --------------  -----------  ------------------
| all             omnia        tất_cả
| and             et           và
| annotation      annotatio    chú_thích
| answer          responsum    trả_lời
| any             quilibet     bất_kỳ
| argmax          argmaxima    argmax
| argmin          argminima    argmin
| args            argumenta    đối_số
| as              ut           như
| asc             ascendens    tăng_dần
| assert          adfirma      khẳng_định
| async           fiet         async
| async_setup     praeparabit  sẽ_chuẩn_bị
| async_teardown  postparabit  sẽ_sau_chuẩn_bị
| at              apud         tại
| await           tacebit      đợi_bỏ
| axis            axis         trục
| batch           gregatim     theo_lô
| be              be           be
| before          before       —
| bench           metior       đo_lường
| between         inter        giữa
| bin             bin          nhị_phân
| bits            bits         bit
| break           rumpe        dừng
| call            ad           gọi
| carry           fer          mang
| case            casu         trường_hợp
| catch           cape         bắt
| causal          causal       causal
| ceil            ceil         làm_tròn_lên
| class           genus        kiểu
| cli             cli          cli
| coalesce        vel          hoặc_nếu_rỗng
| code            code         mã
| column          columna      cột
| command         imperium     lệnh
| commands        imperia      các_lệnh
| comptime        praefixum    tiền_tố
| const           fixum        hằng
| continue        perge        tiếp
| conversion      conversio    chuyển_đổi
| —               conversion   chuyển
| copy            exemplum     sao_chép
| count           numeratio    đếm
| cursor          cursor       con_trỏ
| debug           vide         xem
| default         ceterum      mặc_định
| desc            descendens   giảm_dần
| describe        probandum    đối_tượng_kiểm_thử
| description     descriptio   mô_tả
| device          machina      thiết_bị
| do              fac          làm
| each            singula      từng
| elif            sin          nếukhôngthì
| eligible        idonea       đủ_điều_kiện
| else            secus        khác
| embed           insere       nhúng
| empty           vacua        tập_rỗng
| enum            ordo         liệt_kê
| errors          errata       lỗi
| exclusive       ante         trước
| exclusive       exclusive    exclusive
| exit            exitus       thoát
| expect_failure  erratur      mong_đợi_thất_bại
| false           falsum       sai
| first           prima        đầu_tiên
| flaky           fragilis     mong_manh
| floor           floor        làm_tròn_xuống
| fn              functio      hàm
| for             itera        lặp
| format          scriptum     văn_bản_hóa
| fragment        fragment     mảnh
| free            liber        tự_do
| from            ex           từ
| full            full         full
| future          futura       tương_lai
| generator       fiunt        sinh
| global          ubique       toàn_cục
| guard           custodi      canh_gác
| half            half         half
| half_even       half_even    nửa_chẵn
| hex             hex          thập_lục_phân
| if              si           nếu
| implements      implet       thực_thi
| import          importa      nhập
| inclusive       inclusive    inclusive
| inclusive       usque        tới
| interface       implendum    giao_ước
| interleaved     interleaved  interleaved
| internal        interna      nội_bộ
| is              est          là
| kernel          nucleum      hạt_nhân
| lambda          clausura     đóng
| lane            lane         làn
| le              le           le
| let             sit          đặt
| line            lineam       dòng
| long            longum       dài
| main            incipit      bắt_đầu
| match           discerne     phân_tích
| max             maxima       lớn_nhất
| min             minima       nhỏ_nhất
| module          regio        vùng
| mut             varia        khả_biến
| mut             varia        khả_biến
| name            nomen        tên
| nan             nonnumerus   nan
| not             non          không
| null            nulla        vắng
| oct             oct          bát_phân
| only            solum        chỉ
| only_in         solum_in     chỉ_trong
| operand         operandus    toán_hạng
| option          optio        tùy_chọn
| optional        sponte       tự_nguyện
| options         optiones     lựa_chọn
| or              aut          hoặc
| order           order        order
| own             penes        sở_hữu
| page            pagina       trang
| panic           mori         chết
| pass            tacet        im_lặng
| per             pro          theo
| print           nota         ghi_chú
| private         privata      riêng_tư
| product         factum       tích
| protected       protecta     bảo_vệ
| public          publica      công_khai
| pure            purus        thuần
| radix           radix        radix
| range           ab           khoảng
| read            lege         đọc
| readonly        immutata     bất_biến
| reduce          reducta      rút_gọn
| ref             de           ra
| reject          reice        từ_chối
| relaxed         laxus        nới_lỏng
| rename          verte        đổi_tên
| repeat          repete       lặp_lại
| require         requirit     yêu_cầu
| rest            ceteri       còn_lại
| return          redde        trả
| scan            scan         scan
| schema          schema       lược_đồ
| self            ego          tôi
| setup           praepara     chuẩn_bị
| shared          commune      dùng_chung
| short           brevis       ngắn
| signed          signatus     có_dấu
| size            magnitudo    kích_thước
| skip            omitte       bỏ_qua
| sort            ordinata     sắp_xếp
| spread          sparge       rải
| static          generis      tĩnh
| step            per          qua
| stop            siste        ngừng
| sum             summa        tổng
| switch          elige        chọn
| tag             tag          nhãn
| teardown        postpara     sau_chuẩn_bị
| test            proba        kiểm_thử
| then            ergo         do_đó
| thread          filum        sợi
| throw           iace         ném
| throws          iacit        ném_lỗi
| timeout         temporis     thời_gian
| todo            futurum      việc_cần_làm
| total           total        total
| trap            capta        bẫy
| true            verum        đúng
| trunc           trunc        cắt_bỏ
| tuple           iuncta       bộ
| type            typus        kiểu_tên
| union           discretio    hợp_nhất
| unsafe          intutus      không_an_toàn
| unsigned        insignatus   không_dấu
| unstable        nondum       không_ổn_định
| until           until        —
| variant         finge        tạo
| version         versio       phiên_bản
| via             via          thông_qua
| visibility      visibilitas  hiển_thị
| warn            mone         cảnh_báo
| while           dum          trong_khi
| with            cum          cùng
| within          intra        trong
| word            verbum       từ_máy
| wrapping        modulus      môđun
| write           scribe       viết
| yield           cede         nhường
```

### Types {#types}

```text locale=la
| English          Latin             Tiếng Việt
| ---------------  ----------------  ----------------
| any              quidlibet         bất_kỳ
| ArithmeticFault  ArithmeticaFault  ArithmeticaFault
| ascii            ascii             ascii
| atomic           atomic            nguyên_tử
| bool             bivalens          logic
| census           census            điều_tra
| channel          sermo             kênh
| char             littera           ký_tự
| clamp            clampa            kẹp_biên
| complex          complexus         phức
| ConversionFault  ConversioFault    ConversioFault
| error            erratum           sai_lầm
| filter           filtrum           bộ_lọc
| finite           finitus           hữu_hạn
| float            fractus           thập_phân
| frame            scrinium          khung
| IndexFault       IndexFault        IndexFault
| instant          instans           thời_điểm
| int              numerus           số
| iterator         cursor_t          bộ_lặp
| json             json              json
| ledger           tabulae           sổ_cái
| list             lista             danh_sách
| map              tabula            bảng
| MapFault         MapFault          MapFault
| matrix           matrix            ma_trận
| never            numquam           không_bao_giờ
| none             nihil             hư_không
| object           objectum          đối_tượng
| pages            paginae           trang
| promise          promissum         lời_hứa
| queue            queue             hàng_đợi
| range            intervallum       miền
| RangeFault       RangeFault        RangeFault
| receive          tuus              nhận
| record           ratio             bản_ghi
| reflect          reflexa           phản_xạ_biên
| regex            regex             chính_quy
| saturating       saturatus         bão_hòa
| send             meus              gửi
| series           series            chuỗi
| set              copia             tập_hợp
| signed           signatus          có_dấu
| sparse           sparsa            thưa
| stack            stack             ngăn_xếp
| string           textus            văn_bản
| tensor           tensor            ten_xo
| trapped          interceptum       mắc_bẫy
| trapping         exactus           chính_xác
| unknown          ignotum           chưa_biết
| unsigned         insignatus        không_dấu
| value            valor             giá_trị
| vector           vector            vectơ
| void             vacuum            trống
| words            verba             từ_máy
| wrap             involuta          vòng_biên
| wrapping_ty      modulus_t         môđun_kiểu
```

### Intrinsics {#intrinsics}

```text locale=la
| English               Latin             Tiếng Việt
| --------------------  ----------------  ------------------
| abs                   abs               abs
| acos                  acos              acos
| acosh                 acosh             acosh
| add                   adde              thêm
| added                 addita            đã_thêm
| added_bias            addita_bias       đã_thêm_độ_lệch
| all                   omnia             tất_cả
| any                   quilibet          bất_kỳ
| append                appende           nối_đuôi
| apply                 applica           áp_dụng
| approx                approximata       xấp_xỉ
| argmax                argmaxima         argmax
| argmin                argminima         argmin
| ascii                 ascii             mãascii
| asin                  asin              asin
| asinh                 asinh             asinh
| at                    apud              tại
| at_least              maxime            ít_nhất
| at_most               minime            nhiều_nhất
| atan                  atan              atan
| atan2                 atan2             atan2
| atanh                 atanh             atanh
| bit_and               coniuncta         và_bit
| bit_and_assign        coniunge          và_bit_gán
| bit_or                disiuncta         hoặc_bit
| bit_or_assign         disiunge          hoặc_bit_gán
| cbrt                  cbrt              cbrt
| ceiling               ceiling           ceiling
| clamp                 clamp             clamp
| compare_exchange      compare_exchange  so_sánh_và_đổi
| complement            complementa       bù
| complemented          complementata     đã_bù
| conj                  conj              conj
| contains              continet          chứa
| control               control           điềukhiển
| cos                   cos               cos
| cosh                  cosh              cosh
| count_nonzero         count_nonzero     count_nonzero
| create                crea              tạo
| cross                 cross             cross
| cross_entropy         cross_entropy     cross_entropy
| cumulate              cumulata          tích_lũy
| delete                dele              xóa
| densify               densata           làm_đặc
| difference            differentia       hiệu
| difference_symmetric  symmetrica        hiệu_đối_xứng
| digit                 digit             chữsố
| divide                divida            chia
| divided               divisa            đã_chia
| dot                   dot               dot
| drain                 exhauri           xả_hết
| drop                  omissa            bỏ_qua
| edge                  limes             biên
| end                   terminus          kết_thúc
| ends_with             finis             kết_thúc_bằng
| eq                    eq                —
| escape                munita            thoát_ký_tự
| exchange              exchange          đổi
| exp                   exp               exp
| exp2                  exp2              exp2
| expanded              expande           mở_rộng
| expm1                 expm1             expm1
| extend                extende           nối_dài
| fill                  reple             điền
| filter                filtrata          lọc
| find                  inventa           tìm
| find                  reperta           tìm
| find_all              collecta          tìm_tất_cả
| finish                fini              kết_thúc
| first                 primus            đầu_tiên
| flatten               flatten           flatten
| flip                  alterna           lật
| flipped               alternata         đã_lật
| floor                 floor             floor
| gather                gather            gather
| gelu                  gelu              gelu
| get                   accipe            lấy
| greater               maior             lớn_hơn
| group                 coetus            nhóm
| has                   habet             có
| hypot                 hypot             hypot
| intersect             inter             giao_với
| intersection          intersectio       giao
| invert                inversa           nghịch_đảo
| is_empty              vacua             rỗng
| iterator              cursor            bộ_lặp
| keys                  claves            khóa
| last                  ultimus           cuối_cùng
| layer_norm            layer_norm        layer_norm
| ldexp                 ldexp             ldexp
| length                longitudo         độ_dài
| less                  minor             nhỏ_hơn
| letter                letter            chữcái
| ln                    ln                ln
| load                  load              nạp
| log10                 log10             log10
| log1p                 log1p             log1p
| log2                  log2              log2
| lower                 lower             viếtthường
| lowercase             minuscula         chữ_thường
| map                   mappata           ánh_xạ
| matches               consentit         khớp
| materialize           materialize       materialize
| matmul                matmul            matmul
| max                   maxima            lớn_nhất_theo_trục
| maximum               maximus           lớn_nhất
| mean                  mean              mean
| min                   minima            nhỏ_nhất_theo_trục
| minimum               minimus           nhỏ_nhất
| modulo                modulata          chia_lấy_dư
| modulo_assign         modula            chia_lấy_dư_gán
| multiplied            multiplicata      đã_nhân
| multiply              multiplica        nhân
| named                 nominatus         đặt_tên
| negate                nega              đổi_dấu
| negated               negativa          đã_đổi_dấu
| neq                   neq               —
| norm                  norm              norm
| normalize             normalize         normalize
| power                 power             power
| put                   pone              đặt
| rank                  rank              rank
| reduce                reducta           rút_gọn
| relu                  relu              relu
| remove_first          decapita          bỏ_đầu
| remove_last           detrahe           bỏ_cuối
| replace               muta              thay
| reshape               reshape           reshape
| reverse               inverte           đảo
| rms_norm              rms_norm          rms_norm
| rope                  rope              rope
| round                 round             round
| scatter               scatter           —
| set                   ponde             thiết_lập
| shape                 shape             shape
| shift                 disloco           dịch
| shift_left            sinistra          dịch_trái
| shift_right           dextra            dịch_phải
| shifted_left          sinistrata        đã_dịch_trái
| shifted_right         dextrata          đã_dịch_phải
| sigmoid               sigmoid           sigmoid
| sign                  sign              sign
| silu                  silu              silu
| sin                   sin               sin
| sinh                  sinh              sinh
| sink                  immerge           chìm
| slice                 sectio            cắt
| softmax               softmax           softmax
| sort                  ordina            sắp_xếp
| sorted                ordinata          đã_sắp_xếp
| space                 space             khoảngtrắng
| split                 divide            tách
| sqrt                  sqrt              sqrt
| start                 principium        bắt_đầu
| starts_with           initium           bắt_đầu_bằng
| store                 store             lưu
| subseteq              subseteq          subseteq
| subtract              subtrahe          trừ
| subtracted            subtracta         đã_trừ
| sum                   summa             tổng
| supseteq              supseteq          supseteq
| swizzle               swizzle           swizzle
| take                  prima             lấy_đầu
| take_last             ultima            lấy_cuối
| tan                   tan               tan
| tanh                  tanh              tanh
| text                  inventum          văn_bản
| transpose             transpose         transpose
| trim                  recide            cắt_khoảng_trắng
| truncate              truncate          truncate
| union                 unio              hợp
| union                 union             hợp
| upper                 upper             viếthoa
| uppercase             maiuscula         chữ_hoa
| values                valores           giá_trị
| view                  formata           khung_nhìn_kiểu
```

---

[All reader locales](/language/reader-locales.html) · [Keyword reference](/language/locales/keywords.html) · [Diagnostics in this locale](/language/locales/diagnostics.html)
