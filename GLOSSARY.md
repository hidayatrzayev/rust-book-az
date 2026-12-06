# Terminlər lüğəti / Glossary

Hər ingilis texniki termininin **bir** Azərbaycanca qarşılığı var və bütün fəsillərdə yalnız o işlədilir
(bax `STYLE.md`, `.claude/skills/rust-book-az/SKILL.md`). Cədvəl `tools/glossary.py` ilə yoxlanılır və
`rustbook-az/src/appendix-08-glossary.md` əlavəsi buradan yaradılır.

- **Status**: `təklif` – Claude-un təklifi, hələ yoxlanılmayıb; `təsdiqlənib` – insan tərəfindən təsdiqlənib.
- **`—saxlanılır—`** – termin ingiliscə qalır və Azərbaycan şəkilçiləri defislə yazılır (*trait-in*, *crate-ə*).
- Terminin ilk işləndiyi yerdə (hər fəsildə) ingiliscə qarşılığı mötərizədə verilir: *sahiblik (ownership)*.
- **Rust-a məxsus terminlər və varlıqlar** ingiliscə qalır, Azərbaycanca qarşılığı mötərizədə verilir (*borrow checker (borc yoxlayıcısı)*). Ümumi proqramlaşdırma terminləri (funksiya, massiv, kompilyator…) Azərbaycanca yazılır.
- `—saxlanılır— (söz)` – termin ingiliscə qalır, ilk işlənmədə Azərbaycanca qarşılığı mötərizədə verilir: *mutable (dəyişə bilən)*.
- Eyni yazılışlı terminlər (iterator, variant, test) mötərizəsiz yazılır, çünki ingiliscə ilə eynidir.
- Kod bloklarında, sətirdaxili kodda və Rust açar sözlərində heç nə dəyişdirilmir.
- `Qeyd` sütununda qeyri-müəyyən yerlər və alternativlər göstərilir.
- Qeyddə **`[gündəlik]`** işarəsi: gündəlik sözdür, ilk işlənmədə də ingiliscə mötərizə yazılmır (*quraşdırmaq*, *brauzer*).
- Qeyddə **`[çoxmənalı]`** işarəsi: Azərbaycanca sözün başqa adi mənası da var (*sətir* = string / line). `tools/glossary.py` mənaları ayıra bilmədiyi üçün ilk işlənmə qaydasını yoxlamır; ingiliscə mötərizə termin mənasında ilk işlənmədə əl ilə yazılır.

| English | Azərbaycanca | Qeyd | Status |
| ------- | ------------ | ---- | ------ |
| variable | dəyişən | Hamının işlətdiyi termin. | təsdiqlənib |
| mutable | —saxlanılır— (dəyişə bilən) | `mut`. İngiliscə qalır, ilk işlənmədə Azərbaycanca qarşılığı mötərizədə verilir: *mutable (dəyişə bilən)*. | təsdiqlənib |
| immutable | —saxlanılır— (dəyişə bilməyən) | İngiliscə qalır: *immutable (dəyişə bilməyən)*. Rust-da dəyişənlər başqa göstəriş verilmədikdə belədir. | təsdiqlənib |
| mutability | —saxlanılır— (dəyişə bilmə) | İngiliscə qalır, çünki *mutable*/*immutable* də belədir. 3-cü fəsil başlığı: "Mutability (dəyişə bilmə)". | təsdiqlənib |
| constant | sabit | `const`. | təsdiqlənib |
| shadowing | —saxlanılır— (kölgələmə) | Rust-a məxsus: eyni adlı yeni dəyişənin köhnəsini "kölgədə qoyması". | təsdiqlənib |
| function | funksiya | [gündəlik] | təsdiqlənib |
| parameter | parametr | [gündəlik] Funksiya təsvirindəki ad. | təsdiqlənib |
| argument | arqument | [gündəlik] Funksiyaya verilən real dəyər. | təsdiqlənib |
| return value | qaytarılan dəyər | | təsdiqlənib |
| statement | bəyanat | `let y = 6;` kimi dəyər qaytarmayan konstruksiya. *ifadə* yalnız expression üçündür. | təsdiqlənib |
| expression | ifadə | [gündəlik] Dəyər qaytaran konstruksiya. | təsdiqlənib |
| value | dəyər | | təsdiqlənib |
| ownership | —saxlanılır— (sahiblik) | Rust-a məxsus anlayış: *ownership (sahiblik)*. | təsdiqlənib |
| move | ötürmə | *Köçürmə* seçilmədi, çünki Azərbaycan IT dilində "copy" mənasında da işlənir. Alternativ: *daşıma*. | təsdiqlənib |
| clone | klonlama | `clone` metodu. | təsdiqlənib |
| copy | kopyalama | `Copy` trait-i; *klonlama*-dan fərqli anlayışdır. | təsdiqlənib |
| drop | drop | `Drop` trait-i və `drop` funksiyası adlarıdır; anlayış kimi də ingiliscə işlədilir. Alternativ: *təmizləmə*. | təsdiqlənib |
| borrowing | —saxlanılır— (borc alma) | Rust-a məxsus anlayış. Alternativ gloss: *borc götürmə*. | təsdiqlənib |
| borrow checker | —saxlanılır— (borc yoxlayıcısı) | Rust-a məxsus: *borrow checker (borc yoxlayıcısı)*. | təsdiqlənib |
| reference | istinad | Alternativ: *referans*. Göstərici (pointer) ilə qarışdırılmamalıdır. | təsdiqlənib |
| mutable reference | —saxlanılır— (dəyişə bilən istinad) | Rust-a məxsus; *mutable (dəyişə bilən)* ilə uyğundur. | təsdiqlənib |
| dangling reference | —saxlanılır— (boşda qalan istinad) | Rust-a məxsus: *dangling reference (boşda qalan istinad)*. Boşalmış yaddaşa işarə edən istinad. | təsdiqlənib |
| slice | dilim | Python-un Azərbaycanca sənədlərindəki "dilimləmə" ilə üst-üstə düşür. | təsdiqlənib |
| string | sətir | [çoxmənalı] `String` və `&str` tipləri kodda olduğu kimi qalır. Mətndə *sətir* həm də “kod/mətn sətri” (line) deməkdir; məna kontekstdən aydın olur. String mənasında fəsildə ilk işlənmədə *sətir (string)* əl ilə yazılır. | təsdiqlənib |
| struct | struktur | `struct` açar sözü kodda qalır. | təsdiqlənib |
| field | sahə | Struktur sahəsi. | təsdiqlənib |
| method | metod | [gündəlik] | təsdiqlənib |
| associated function | —saxlanılır— (əlaqəli funksiya) | Rust-a məxsus: *associated function (əlaqəli funksiya)*. | təsdiqlənib |
| enum | —saxlanılır— | Azərbaycan proqramçıları ingiliscə deyir: *enum-un*, *enum-lar*. Alternativ: *sayma tipi*. | təsdiqlənib |
| variant | variant | Enum-un variantı. Yazılışı ingiliscə ilə eynidir. | təsdiqlənib |
| pattern | şablon | [gündəlik] *nümunə* işlədilmir: o, *listing* üçündür. | təsdiqlənib |
| pattern matching | şablon uyğunlaşdırılması | *şablon* (pattern) sözü ilə uyğundur. | təsdiqlənib |
| match | —saxlanılır— | `match` açar sözü: *match ifadəsi*. | təsdiqlənib |
| crate | —saxlanılır— | Dizayn sənədində nümunə kimi göstərilib: *crate-ə*. | təsdiqlənib |
| package | paket | [gündəlik] Cargo paketi. Hamıya tanış söz olduğu üçün ingiliscə mötərizə yazılmır. | təsdiqlənib |
| module | modul | [gündəlik] | təsdiqlənib |
| path | yol | [çoxmənalı] Modul yolu. Fayl yolu da *yol*-dur; kontekstdən aydın olur. Mətndə *yol* adi mənada da işlənir (*hər yolun bir başlanğıcı var*); path mənasında fəsildə ilk işlənmədə *yol (path)* əl ilə yazılır. | təsdiqlənib |
| scope | əhatə dairəsi | Alternativ: *görünmə sahəsi*. *sahə* (field) ilə qarışmasın deyə seçilməyib. | təsdiqlənib |
| vector | vektor | [gündəlik] `Vec<T>`. | təsdiqlənib |
| hash map | heş cədvəli | `HashMap<K, V>`. Alternativ: ingiliscə saxlamaq. | təsdiqlənib |
| array | massiv | | təsdiqlənib |
| tuple | —saxlanılır— | Tərcümə olunmur: *tuple-lar*, *tuple-ın*. | təsdiqlənib |
| error | xəta | [gündəlik] | təsdiqlənib |
| recoverable error | bərpa olunan xəta | `Result`. | təsdiqlənib |
| unrecoverable error | bərpa olunmayan xəta | `panic!`. | təsdiqlənib |
| panic | —saxlanılır— | Termin kimi ingiliscə qalır (*panic-lər*, `panic!` makrosu). Mətndə anlayışı izah edərkən adi dildə *panika* sözündən istifadə etmək olar (məs. "proqram panikaya düşür"), amma termin özü *panic* yazılır. | təsdiqlənib |
| generic | —saxlanılır— | Tərcümə olunmur: *generic-lər*, *generic-ə*. | təsdiqlənib |
| trait | —saxlanılır— | Dizayn sənədində nümunə kimi göstərilib: *trait-in*. | təsdiqlənib |
| trait bound | —saxlanılır— (trait məhdudiyyəti) | Rust-a məxsus. | təsdiqlənib |
| lifetime | —saxlanılır— (ömür müddəti) | Rust-a məxsus; `'a` kimi annotasiyalar kodda qalır. | təsdiqlənib |
| closure | —saxlanılır— | Tərcümə olunmur: *closure-lar*, *closure-ları*, *closure-ın* (qalın sait şəkilçisi, insan tərəfindən təsdiqlənib). Türk tərcüməsində bu termin *kapanma/kapanış/kapama* kimi üç cür verilmişdi; ingiliscə saxlamaq bu problemi aradan qaldırır. | təsdiqlənib |
| iterator | iterator | Yazılışı ingiliscə ilə eynidir. | təsdiqlənib |
| smart pointer | —saxlanılır— (ağıllı göstərici) | İngiliscə qalır, ilk işlənmədə Azərbaycanca qarşılığı mötərizədə: *smart pointer-lər (ağıllı göstəricilər)*. Şəkilçi tələffüzə görə: *pointer-lər*. | təsdiqlənib |
| thread | axın | Ümumi anlayışdır: ilk işlənmədə *axın (thread)*. *main thread* → *əsas axın*, *spawn a thread* → *axın yaratmaq*, *thread pool* → *axın hovuzu*. `thread::spawn` kimi kod dəyişmir. *stream* ingiliscə qaldığı üçün qarışmır; *idarəetmə axını* (control flow) başqa anlayışdır. | təsdiqlənib |
| compiler | kompilyator | [gündəlik] | təsdiqlənib |
| stack | —saxlanılır— | Tərcümə olunmur: *stack-də*, *stack-dən*. Kontekstdə bunun yaddaşa aid olduğu izah edilir (məs. "yaddaşın stack hissəsi"). *heap* ilə qarışmır (Türk tərcüməsində ikisi də *yığın* idi). | təsdiqlənib |
| heap | —saxlanılır— | *stack*-dən fərqli: *heap-də*. Kontekstdə yaddaşa aid olduğu izah edilir. | təsdiqlənib |
| type | tip | [gündəlik] | təsdiqlənib |
| integer | tam ədəd | | təsdiqlənib |
| floating-point number | üzən nöqtəli ədəd | Alternativ: *həqiqi ədəd*. | təsdiqlənib |
| macro | makro | [gündəlik] `println!`, `vec!` kimi makroların adları kodda qalır. | təsdiqlənib |
| attribute | atribut | `#[derive(...)]` və s. | təsdiqlənib |
| test | test | Yazılışı ingiliscə ilə eynidir. | təsdiqlənib |
| keyword | açar söz | | təsdiqlənib |
| loop | dövr | | təsdiqlənib |
| branch | budaq | `if` budaqları. | təsdiqlənib |
| comment | şərh | | təsdiqlənib |
| library | kitabxana | [gündəlik] | təsdiqlənib |
| command line | komanda sətri | | təsdiqlənib |
| directory | direktoriya | [gündəlik] Fayl sistemi direktoriyası; ingiliscə "folder" də bu sözlə tərcümə olunur (*qovluq* yox: proqramçılar *direktoriya* deyir). Kitabın bütün mətnində və README-də bu işlədilir. `cd`, `mkdir` kimi əmrlər kodda qalır. | təsdiqlənib |

## Yeni təkliflər: ön söz, giriş və 1-ci fəsil (Task 9)

| English | Azərbaycanca | Qeyd | Status |
| ------- | ------------ | ---- | ------ |
| build | —saxlanılır— | Proqramçılar belə deyir: *build etmək*, *debug build-i*, *build sistemi*, *build aləti*. Alternativ: *yığmaq / yığım*. | təsdiqlənib |
| compile | kompilyasiya etmək | [gündəlik] İsim: *kompilyasiya*. `compiler` → *kompilyator* ilə uyğundur. | təsdiqlənib |
| package manager | paket meneceri | [gündəlik] Cargo: "Rust-ın paket meneceri və build sistemi". | təsdiqlənib |
| dependency | asılılıq | *asılılıqlar*; "kodunuzun asılı olduğu kitabxanalar". | təsdiqlənib |
| executable | icra olunan fayl | [gündəlik] "binary executable" → *icra olunan binar fayl*. | təsdiqlənib |
| binary | binar fayl | [gündəlik] Kontekstdə sadəcə *binar*: "binar faylı işə salmaq". Gələcəkdə *binary crate* → *binar crate*. | təsdiqlənib |
| source code | mənbə kodu | [gündəlik] *source file* → *mənbə faylı*. Alternativ: *qaynaq kodu*. | təsdiqlənib |
| release | reliz | [gündəlik] *reliz üçün build*, *reliz profili*. "yeni versiya" kimi adi mənada *versiya* (*buraxılış* edition üçündür). | təsdiqlənib |
| debug | —saxlanılır— | *debug build-i*, *debug məlumatı*. Alternativ: *sazlama*. | təsdiqlənib |
| optimization | optimizasiya | [gündəlik] optimizasiya etmək, optimizasiya olunmuş | təsdiqlənib |
| profile | profil | [gündəlik] Cargo profili: *dev*, *release*. | təsdiqlənib |
| stable | stabil | [gündəlik] *stabil versiya*. Alternativ: *sabit* (amma *sabit* = constant). | təsdiqlənib |
| edition | buraxılış | [gündəlik] Rust-ın buraxılışları (2015, 2018, 2021, 2024): *Rust-ın 2015 il buraxılışı*, *2024 buraxılışı*. `edition` açarı kod kimi qalır. Kitabın nəşri isə *nəşr*. | təsdiqlənib |
| memory | yaddaş | [gündəlik] | təsdiqlənib |
| memory safety | yaddaş təhlükəsizliyi | | təsdiqlənib |
| systems programming | sistem proqramlaşdırması | [gündəlik] | təsdiqlənib |
| low-level | aşağı səviyyəli | [gündəlik] *high-level* → *yüksək səviyyəli*. | təsdiqlənib |
| zero-cost abstraction | sıfır xərcli abstraksiya | | təsdiqlənib |
| concurrency | —saxlanılır— (eyni vaxtlılıq) | Proqramçılara tanış termindir; lazım olduqda kontekstdə izah edilir: *concurrency-ni*, *concurrent proqramlaşdırma*. 16-cı fəsildə *paralellik* (parallelism) ilə fərqləndirilir. | təsdiqlənib |
| parallelism | paralellik | [gündəlik] *concurrency*-dən fərqli anlayışdır. | təsdiqlənib |
| standard library | standart kitabxana | [gündəlik] | təsdiqlənib |
| application programming interface (API) | proqramlaşdırma interfeysi (API) | Tam ingiliscə ad *(Application Programming Interface, API)* bütün kitabda yalnız bir dəfə, ilk işləndiyi yerdə (Giriş). Sonrakı fəsillərdə ilk işlənmədə *proqramlaşdırma interfeysi (API)*, sonra sadəcə *API*. | təsdiqlənib |
| integrated development environment (IDE) | inteqrasiya olunmuş inkişaf mühiti (IDE) | İlk dəfədən sonra sadəcə *IDE*. | təsdiqlənib |
| shell | —saxlanılır— | *shell-də*. Kitab *terminal* və *shell* sözlərini yanaşı işlədir; *terminal* yazılışı eynidir. | təsdiqlənib |
| linker | —saxlanılır— | Alternativ: *əlaqələndirici* (akademik səslənir). | təsdiqlənib |
| flag | —saxlanılır— (bayraq) | Komanda sətri flag-i: `--vcs` flag-i, `--release` flag-i ilə. | təsdiqlənib |
| Rustacean | Rust-çı | Rust icmasının özünə verdiyi zarafatyana ad (*crustacean* “xərçəngkimilər” sözü ilə söz oyunu): *Rust-çılar*, *Rust-çıların*. İngiliscə adı yalnız ch01-01-də bir dəfə verilir. | təsdiqlənib |
| version control system | versiya nəzarəti sistemi | [gündəlik] | təsdiqlənib |
| repository | repozitoriya | [gündəlik] README-də artıq işlədilib. | təsdiqlənib |
| bug | baq | [gündəlik] Proqramçı dilində *baq*; *xəta* (error) ilə fərqləndirilir. Alternativ: *səhv*. | təsdiqlənib |
| error message | xəta mesajı | [gündəlik] *warning* → *xəbərdarlıq*. | təsdiqlənib |
| refactoring | refaktorinq | [gündəlik] | təsdiqlənib |
| code review | kod revyu | [gündəlik] *kod revyusu*, *kod revyusunda*, *kod revyu zamanı*. | təsdiqlənib |
| open source | açıq mənbə | [gündəlik] *açıq mənbəli layihələr*. | təsdiqlənib |
| implementation | realizasiya | [gündəlik] Fel: *realizə etmək*. Vacibdir: 5-ci və 10-cu fəsillərdə *implement a trait* → *trait-i realizə etmək*. Alternativ: *implementasiya*. | təsdiqlənib |
| syntax | sintaksis | [gündəlik] | təsdiqlənib |
| declaration | elan | [gündəlik] "funksiyanı elan etmək". | təsdiqlənib |
| function body | funksiyanın gövdəsi | *gövdə*. | təsdiqlənib |
| data structure | data strukturu | [gündəlik] Proqramçıların gündəlik dilinə yaxın forma. | təsdiqlənib |
| collection | kolleksiya | [gündəlik] | təsdiqlənib |
| control flow | idarəetmə axını | | təsdiqlənib |
| functional programming | funksional proqramlaşdırma | [gündəlik] | təsdiqlənib |
| object-oriented programming | obyektyönümlü proqramlaşdırma | | təsdiqlənib |
| privacy | məxfilik | 7-ci fəsil: *məxfilik qaydaları*. | təsdiqlənib |
| public | —saxlanılır— (açıq) | `pub`. Anlayış kimi: *public (açıq)*. "public API" kimi birləşmələrdə Azərbaycanca əvvəl gəlir: *açıq (public) proqramlaşdırma interfeysi*. | təsdiqlənib |
| private | —saxlanılır— (gizli) | | təsdiqlənib |
| future | —saxlanılır— | 17-ci fəsil (`Future` trait-i). Girişdə yalnız adı çəkilir. | təsdiqlənib |
| stream | —saxlanılır— | 17-ci fəsil. *axın* thread üçündür, ona görə stream ingiliscə qalır. | təsdiqlənib |
| task | —saxlanılır— | 17-ci fəsildə async task. Adi mənada *tapşırıq*. | təsdiqlənib |
| unsafe Rust | —saxlanılır— | | təsdiqlənib |
| nightly Rust | —saxlanılır— | | təsdiqlənib |
| derivable trait | derive edilə bilən trait | `#[derive]` atributu ilə. | təsdiqlənib |
| ahead-of-time compiled | əvvəlcədən kompilyasiya olunan | | təsdiqlənib |
| cache | keş | [gündəlik] | təsdiqlənib |
| native | nativ | [gündəlik] *nativ kitabxanalar* (native libraries), *nativ kod*. *yerli* işlədilmir: *lokal* (local) kimi səslənir. | təsdiqlənib |
| print | ekrana çıxarmaq | [gündəlik] Proqramçıların danışıq dili: *ekrana mətn çıxarır*, *sətir ekrana çıxarılır*; obyektsiz: *terminala `Hello, world!` çıxmalıdır*. Kontekst aydındırsa sadəcə *çıxarmaq*. *çap etmək* yalnız kağız/nəşr mənasındadır (*çap və elektron formatda*). `println!` kodda qalır. | təsdiqlənib |

## Yeni təkliflər 2: 1-ci fəsil üçün əlavə terminlər (Task 9)

| English | Azərbaycanca | Qeyd | Status |
| ------- | ------------ | ---- | ------ |
| install | quraşdırmaq | [gündəlik] *quraşdırma* (installation), *quraşdırılıb* (installed), *installer* → *quraşdırıcı*. *yükləmək* yalnız download üçündür; ikisi eyni cümlədə ayrı addımlardır. | təsdiqlənib |
| uninstall | silmək | [gündəlik] "Rust-ı silmək". | təsdiqlənib |
| update | yeniləmək | [gündəlik] *yeniləmə*. | təsdiqlənib |
| download | yükləmək | [gündəlik] İnternetdən götürmək: *yükləmə*, *yüklənmiş*. Install mənasında işlədilmir (bax *quraşdırmaq*). | təsdiqlənib |
| operating system | əməliyyat sistemi | [gündəlik] | təsdiqlənib |
| documentation | dokumentasiya | [gündəlik] Proqramçı dili. Alternativ: *sənədlər*. | təsdiqlənib |
| script | skript | [gündəlik] | təsdiqlənib |
| text editor | mətn redaktoru | [gündəlik] | təsdiqlənib |
| configuration | konfiqurasiya | [gündəlik] *konfiqurasiya faylı*. | təsdiqlənib |
| output | —saxlanılır— | Mətndə mümkün olduqda təsviri ifadə ilə verilir: *terminalda görəcəyiniz mətn*, *komandanın ekrana çıxardığı mətn*, *bu mətni görmürsünüzsə*. Texniki mənada ingiliscə qalır: *standard output* → *standart output*; şəkilçi tələffüzə görə ("autput"): *output*-u, *output*-a. *çıxış* işlədilmir, çünki *exit code* → *çıxış kodu* ilə qarışır. | təsdiqlənib |
| prompt | —saxlanılır— | Komanda sətri prompt-u (`$`). Alternativ: *dəvət*. | təsdiqlənib |
| file extension | fayl genişlənməsi | [gündəlik] Konkret genişlənmədən danışarkən: *.rs genişlənməsi*, *.rs genişlənməli fayl*. | təsdiqlənib |
| home directory | ev direktoriyası | [gündəlik] | təsdiqlənib |
| top-level directory | kök direktoriya | [gündəlik] Layihənin kök direktoriyası. | təsdiqlənib |
| underscore | alt xətt | [gündəlik] `_`. | təsdiqlənib |
| semicolon | nöqtəli vergül | [gündəlik] `;`. | təsdiqlənib |
| curly brackets | fiqurlu mötərizələr | [gündəlik] `{}`. | təsdiqlənib |
| parentheses | mötərizələr | [gündəlik] `()`; dəqiqlik lazımdırsa *dairəvi mötərizələr*. | təsdiqlənib |
| ecosystem | ekosistem | [gündəlik] | təsdiqlənib |
| tool | alət | [gündəlik] *tooling* → *alətlər*. *build tool* → *build aləti*. | təsdiqlənib |
| formatter | formatlama aləti | [gündəlik] *format* (fel) → *formatlamaq*. | təsdiqlənib |
| code completion | kodun avtomatik tamamlanması | [gündəlik] | təsdiqlənib |
| developer | developer | Proqramçılar özləri belə deyir: *developer-lər*. *programmer* → *proqramçı*. Alternativ: hər ikisi *proqramçı*. | təsdiqlənib |
| software | proqram təminatı | [gündəlik] | təsdiqlənib |
| production | production | "production-da işlətmək". Alternativ: *real istifadə mühiti*. | təsdiqlənib |
| web server | veb server | [gündəlik] | təsdiqlənib |
| web service | veb servis | [gündəlik] | təsdiqlənib |
| browser | brauzer | [gündəlik] | təsdiqlənib |
| multithreaded | çoxaxınlı | *single-threaded* → *təkaxınlı*. *axın* (thread) ilə uyğundur. | təsdiqlənib |
| async / await | —saxlanılır— | `async`/`await` açar sözləri; anlayış kimi də ingiliscə. *asynchronous programming* → *asinxron proqramlaşdırma*. | təsdiqlənib |
| idiom | idiom | Rust idiomları. | təsdiqlənib |
| operator | operator | Yazılışı eynidir. | təsdiqlənib |
| network | şəbəkə | [gündəlik] | təsdiqlənib |
| system variable | sistem dəyişəni | `%PATH%`. *environment variable* → *mühit dəyişəni* (12-ci fəsil). | təsdiqlənib |
| commit hash | commit heşi | [gündəlik] Git commit-i: *commit-in*. | təsdiqlənib |
| dynamic language | dinamik proqramlaşdırma dili | [gündəlik] Ruby, Python, JavaScript. Adətən tam forma; eyni cümlədə təkrar olunarsa və ya kontekst aydındırsa qısaca *dinamik dil*. | təsdiqlənib |
| legacy code | legacy kod | [gündəlik] Proqramçı dili: *legacy kodu dəyişmək*. *köhnə kod* sadəcə "əvvəlki versiya" mənasında işlədilə bilər. | təsdiqlənib |
| contribute | töhfə vermək | [gündəlik] *contributor* → *töhfə verən*; *Rust icmasının töhfələri ilə*. | təsdiqlənib |
| machine learning | maşın öyrənməsi | | təsdiqlənib |
| embedded device | daxili (embedded) qurğu | İlk işlənmədə ingiliscə söz terminin içində: *daxili (embedded) qurğular*; sonra *daxili qurğu*. *embedded system* → *daxili sistem*. | təsdiqlənib |
| Internet of Things (IoT) | Əşyaların İnterneti (IoT) | Mötərizədə ingiliscə abreviatura; *IoT tətbiqləri*. | təsdiqlənib |
| benchmark | bençmark | [gündəlik] Fel: *bençmark etmək*; *bençmark testləri*. `#[bench]` kimi kod dəyişmir. | təsdiqlənib |
| troubleshooting | problemlərin aradan qaldırılması | [gündəlik] 1.1 bölməsinin başlığı; lövbər `#problemlərin-aradan-qaldırılması`. | təsdiqlənib |
| listing | nümunə | [gündəlik] *Listing 1-1* → *Nümunə 1-1*; şəkilçi rəqəmə görə: *Nümunə 1-1-dəki kod*, *Nümunə 1-2-də*. Kod blokunun altındakı etiketi və yuxarıdakı *Filename:* → *Fayl:* etiketini `tools/az_listing.py` tərcümə edir. Ümumi mənada da (*kitabdakı nümunələr*). | təsdiqlənib |
| generate | generasiya etmək | [gündəlik] *kod generasiya etmək*; isim: *kod generasiyası*. Sadə “yaratmaq” (create) mənasında *yaratmaq* qalır. | təsdiqlənib |
| option (command-line) | opsiya | [gündəlik] Komanda sətri opsiyası: *`/B` opsiyası*, *`--release` opsiyası ilə*. Mətndə *option* yazılıbsa *opsiya*, *flag* yazılıbsa *flag* (bax *flag*). Rust-ın `Option` tipi kodda olduğu kimi qalır. | təsdiqlənib |
| team | komanda | [gündəlik] *Rust komandası* (the Rust team). *komanda* həm də command deməkdir; məna kontekstdən aydın olur. | təsdiqlənib |
| detail | detal | [gündəlik] *üç vacib detal*, *aşağı səviyyəli detallar*, *mövzunun detallarına girmək*. *təfərrüat* işlədilmir. *for details, see …* → *ətraflı məlumat üçün … baxın*. | təsdiqlənib |
| pass (an argument) | ötürmək | [gündəlik] *`println!`-ə arqument kimi ötürürük*, *funksiyaya istinad ötürmək*. *move* (sahiblik) isə isim kimi *ötürmə* (bax *move*); məna kontekstdən aydın olur. | təsdiqlənib |
| default | defolt | [gündəlik] Texniki isim/sifət kimi: *defolt dəyər*, *defolt realizasiya*, `Default` trait-i. Mətndə *by default* mümkün olduqda təsviri ifadə ilə verilir: *başqa göstəriş verilmədikdə* (✗ *defolt olaraq*). *standart* işlədilmir (standard → *standart kitabxana* ilə qarışır); *susmaya görə* rus dilindən kalkadır. | təsdiqlənib |
| development | proqram üzərində işləmək | [gündəlik] Proqram təminatı prosesi mənasında təsviri ifadə ilə verilir: *one for development* → *proqram üzərində işlədiyiniz mərhələ üçün*. *inkişaf* (“böyümə”) yalnız hazır birləşmədə: *inteqrasiya olunmuş inkişaf mühiti (IDE)*. Cargo-nun `dev` profili və *development dependencies* (14-cü fəsil) kodda/adda olduğu kimi qalır; mətndə izahı bu sətrə uyğun. | təsdiqlənib |
| garbage collector | zibil toplayıcı | 4-cü fəsil: *zibil toplayıcı (garbage collector)*. Alternativlər: *zibil yığan*; ingiliscə saxlamaq (*garbage collector*, GC). | təsdiqlənib |
| garbage collection | zibil toplama | *garbage collector* → *zibil toplayıcı* ilə uyğundur. Alternativlər: *zibil yığma*; ingiliscə saxlamaq. | təsdiqlənib |
| data | data | [gündəlik] *data strukturu* ilə uyğundur; şəkilçi: *datanı*, *datanın*, *dataya*. *verilənlər* işlədilmir. | təsdiqlənib |
| input | —saxlanılır— (daxil edilən məlumat) | 2-ci fəsil. *output* ilə uyğun: mümkün olduqda təsviri ifadə (*istifadəçinin daxil etdiyi məlumat*), texniki mənada ingiliscə: *standart input*, *input*-u, *input*-lar. *giriş* işlədilmir (*giriş nöqtəsi* = entry point). Alternativlər: *daxiletmə*, *giriş*. | təklif |
| prelude | —saxlanılır— (avtomatik import olunanlar) | 2-ci fəsil: standart kitabxananın və ya crate-in `prelude`-u. Alternativlər: *ön yükləmə*, *ilkin dəst*. | təklif |
| instance | instansiya | 2-ci fəsil: *`String`-in yeni instansiyası*. *nümunə* listing üçündür. Alternativlər: *nüsxə* (kitab dili), *ekzemplyar* (rus kalkası), *obyekt* (OOP *object* ilə qarışır). | təklif |
| handle | —saxlanılır— (tutacaq) | 2-ci fəsil: *standart input handle*. Alternativlər: *deskriptor* (texniki cəhətdən başqa anlayış), *tutacaq* (tək işlənəndə qəribə səslənir). | təklif |
| handle (an error, input) | emal etmək | [gündəlik] *xətanı emal etmək*, *xətaların emalı*, *input-u emal etmək* (process). Alternativlər: *idarə etmək*, *handle etmək*. | təklif |
| arm | qol | 2-ci, 6-cı fəsil: `match` ifadəsinin qolu (*match arm*). *budaq* branch üçündür. Alternativ: *hal*. | təklif |
| placeholder | —saxlanılır— (yer tutucu) | 2-ci fəsil: `println!`-dəki `{}`; *placeholder*-lər. Alternativ: *yer tutucu* (Azərbaycanca). | təklif |
| registry | reyestr | 2-ci fəsil: Crates.io reyestri. | təklif |
| Semantic Versioning | Semantik Versiyalaşdırma | 2-ci fəsil: standartın adı; qısa forması *SemVer* dəyişmir. *semantic version* → *semantik versiya*. | təklif |
| patch release | düzəliş (patch) versiyası | 2-ci fəsil. Alternativ: *patch versiyası*. | təklif |
| range | diapazon | [gündəlik] *diapazon ifadəsi* (`1..=100`). Alternativ: *aralıq*. | təklif |
| type inference | tip çıxarışı | 2-ci fəsil. Fel: *Rust tipi özü müəyyən edir*. Alternativ: *tipin avtomatik müəyyən edilməsi*. | təklif |
| unsigned | işarəsiz | 2-ci, 3-cü fəsil: *işarəsiz tam ədəd*; *signed* → *işarəli*. | təklif |
| annotation | annotasiya | [gündəlik] *tip annotasiyası*; fel: *annotasiya etmək*. | təklif |
| iteration | iterasiya | [gündəlik] *dövrün növbəti iterasiyası*. Alternativ: *addım*. | təklif |
| whitespace | boşluq simvolu | [gündəlik] *boşluq simvolları*. | təklif |
| newline | yeni sətir simvolu | [gündəlik] `\n`. | təklif |
| carriage return | karetka qayıdışı | `\r`. Alternativ: ingiliscə saxlamaq. | təklif |
| crash | çökmək | [gündəlik] *proqram çökür*, *proqramı çökdürmək*. Alternativ: *crash olmaq*. | təklif |
| bind | bağlamaq | [gündəlik] *dəyişəni dəyərə bağlamaq*. | təklif |
| call (a function) | çağırmaq | [gündəlik] isim: *çağırış*. | təklif |
| import | —saxlanılır— | Proqramçı dili: *import etmək*, *import olunmuş*. Alternativ: *idxal etmək* (kitab dili). | təklif |
| seed | başlanğıc dəyəri | 2-ci fəsil: təsadüfi ədəd generatorunun *başlanğıc dəyəri (seed)*. | təklif |
| snip (`// --snip--`) | `// --ixtisar--` | Kod nümunələrində buraxılmış hissəni göstərən şərh. Alternativlər: `// --qısaldılıb--`, `// ...`, ingiliscə saxlamaq. | təklif |
