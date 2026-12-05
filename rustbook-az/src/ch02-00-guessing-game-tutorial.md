# Ədəd tapma oyununu proqramlaşdırmaq

Gəlin birlikdə praktik bir layihə üzərində işləyərək Rust-ı öyrənməyə başlayaq!
Bu fəsil sizi bir neçə geniş yayılmış Rust anlayışı ilə tanış edir və onlardan
real proqramda necə istifadə olunduğunu göstərir. `let`, `match`, metodlar,
*associated function*-lar (əlaqəli funksiyalar), xarici *crate*-lər və başqa
mövzular haqqında öyrənəcəksiniz! Növbəti fəsillərdə bu ideyaları daha ətraflı
araşdıracağıq. Bu fəsildə isə sadəcə əsasları məşq edəcəksiniz.

Proqramlaşdırmaya yeni başlayanlar üçün klassik bir məsələni realizə edəcəyik:
ədəd tapma oyununu. Oyun belə işləyir: proqram 1 ilə 100 arasında təsadüfi tam
ədəd (integer) generasiya edir. Sonra oyunçudan təxminini daxil etməyi xahiş
edir. Təxmin daxil edildikdən sonra proqram onun çox kiçik və ya çox böyük
olduğunu bildirir. Təxmin düzgündürsə, oyun təbrik mesajı çıxarır və başa çatır.

## Yeni layihənin qurulması

Yeni layihə qurmaq üçün 1-ci fəsildə yaratdığınız _projects_ direktoriyasına
keçin və Cargo ilə yeni layihə yaradın:

```console
$ cargo new guessing_game
$ cd guessing_game
```

Birinci komanda, `cargo new`, layihənin adını (`guessing_game`) birinci
arqument kimi qəbul edir. İkinci komanda yeni layihənin direktoriyasına keçir.

Generasiya olunmuş _Cargo.toml_ faylına baxın:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Fayl adı: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

1-ci fəsildə gördüyünüz kimi, `cargo new` sizin üçün “Hello, world!” proqramı
generasiya edir. _src/main.rs_ faylına baxın:

<span class="filename">Fayl adı: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

İndi `cargo run` komandası ilə bu “Hello, world!” proqramını bir addımda
kompilyasiya edib işə salaq:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

Layihəni tez-tez dəyişib yoxlamaq lazım olanda `run` komandası çox işə yarayır.
Bu oyunda da belə edəcəyik: hər addımı növbətinə keçməzdən əvvəl tez test
edəcəyik.

_src/main.rs_ faylını yenidən açın. Bütün kodu bu faylda yazacaqsınız.

## Təxminin emal edilməsi

Ədəd tapma oyununun birinci hissəsi istifadəçidən *input* (daxil edilən
məlumat) istəyəcək, onu emal edəcək və onun gözlənilən formada olduğunu
yoxlayacaq. Başlamaq üçün oyunçuya təxminini daxil etmək imkanı verəcəyik.
Nümunə 2-1-dəki kodu _src/main.rs_ faylına yazın.

<Listing number="2-1" file-name="src/main.rs" caption="İstifadəçidən təxmin alıb onu ekrana çıxaran kod">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```

</Listing>

Bu kodda çoxlu məlumat var, ona görə də gəlin onu sətir-sətir nəzərdən keçirək.
İstifadəçidən *input* alıb nəticəni ekrana çıxarmaq üçün `io` (input/output)
kitabxanasını əhatə dairəsinə (scope) gətirməliyik. `io` kitabxanası `std`
adlanan standart kitabxanadan gəlir:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

Rust standart kitabxanada təyin olunmuş bir sıra elementləri hər proqramın
əhatə dairəsinə avtomatik gətirir. Bu topluya *prelude* (avtomatik import
olunanlar) deyilir. Onun bütün məzmununu [standart kitabxananın
dokumentasiyasında][prelude] görə bilərsiniz.

İstifadə etmək istədiyiniz tip (type) *prelude*-da yoxdursa, onu `use`
bəyanatı (statement) ilə açıq şəkildə əhatə dairəsinə gətirməlisiniz.
`std::io` kitabxanası sizə bir sıra faydalı imkanlar verir, o cümlədən
istifadəçinin daxil etdiyi məlumatı qəbul etmək imkanı.

1-ci fəsildə gördüyünüz kimi, `main` funksiyası proqramın giriş nöqtəsidir:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

`fn` sintaksisi yeni funksiya elan edir; `()` mötərizələri parametrlərin
olmadığını göstərir; `{` fiqurlu mötərizəsi isə funksiyanın gövdəsini
(function body) başladır.

Yenə 1-ci fəsildən bildiyiniz kimi, `println!` ekrana sətir (string) çıxaran
makrodur:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

Bu kod oyunun nə olduğunu bildirən və istifadəçidən məlumat daxil etməsini
xahiş edən mesaj çıxarır.

### Dəyərləri dəyişənlərdə saxlamaq

Sonra istifadəçinin daxil etdiyi məlumatı saxlamaq üçün *dəyişən* (variable)
yaradacağıq:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

İndi proqram maraqlı olmağa başlayır! Bu kiçik sətirdə çox şey baş verir.
Dəyişəni yaratmaq üçün `let` bəyanatından istifadə edirik. Başqa bir nümunə:

```rust,ignore
let apples = 5;
```

Bu sətir `apples` adlı yeni dəyişən yaradır və onu `5` dəyərinə (value)
bağlayır. Rust-da dəyişənlər başqa göstəriş verilmədikdə *immutable* (dəyişə
bilməyən) olur: dəyişənə dəyər verdikdən sonra həmin dəyər dəyişməyəcək. Bu
anlayışı 3-cü fəsildəki [“Dəyişənlər və mutability”][variables-and-mutability]<!-- ignore -->
bölməsində ətraflı müzakirə edəcəyik. Dəyişəni *mutable* (dəyişə bilən) etmək
üçün onun adından əvvəl `mut` yazırıq:

```rust,ignore
let apples = 5; // immutable
let mut bananas = 5; // mutable
```

> Qeyd: `//` sintaksisi sətrin sonunadək davam edən şərhi (comment) başladır.
> Rust şərhlərin içindəki hər şeyi nəzərə almır. Şərhləri
> [3-cü fəsildə][comments]<!-- ignore --> daha ətraflı müzakirə edəcəyik.

Ədəd tapma oyununa qayıdaq. Artıq bilirsiniz ki, `let mut guess` `guess` adlı
*mutable* dəyişən yaradır. Bərabərlik işarəsi (`=`) Rust-a dəyişənə indi
nəyisə bağlamaq istədiyimizi bildirir. Bərabərlik işarəsinin sağında `guess`-in
bağlandığı dəyər durur: bu, `String::new` funksiyasının çağırılmasının
nəticəsidir. `String::new` funksiyası `String`-in yeni instansiyasını
(instance) qaytarır. [`String`][string]<!-- ignore --> standart kitabxananın
təqdim etdiyi sətir tipidir: o, böyüyə bilən, UTF-8 ilə kodlaşdırılmış mətn
parçasıdır.

`::new` sətrindəki `::` sintaksisi `new`-un `String` tipinə aid *associated
function* olduğunu göstərir. _Associated function_ tipə, bu halda `String`-ə
realizə olunmuş funksiyadır. Bu `new` funksiyası yeni, boş sətir yaradır.
`new` funksiyasına bir çox tipdə rast gələcəksiniz, çünki bu, hansısa yeni
dəyər yaradan funksiyalar üçün geniş yayılmış addır.

Ümumilikdə, `let mut guess = String::new();` sətri hazırda `String`-in yeni,
boş instansiyasına bağlanmış *mutable* dəyişən yaradıb. Uf!

### İstifadəçidən input almaq

Xatırlayın ki, proqramın birinci sətrində `use std::io;` ilə standart
kitabxananın input/output imkanlarını proqrama qoşmuşduq. İndi `io` modulundan
`stdin` funksiyasını çağıracağıq. Bu funksiya istifadəçinin daxil etdiyi
məlumatla işləməyə imkan verəcək:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

Proqramın əvvəlində `io` modulunu `use std::io;` ilə import etməsəydik, bu
funksiyadan yenə də istifadə edə bilərdik: sadəcə çağırışı `std::io::stdin`
kimi yazmalı olardıq. `stdin` funksiyası
[`std::io::Stdin`][iostdin]<!-- ignore --> tipinin instansiyasını qaytarır. Bu
tip terminalınızın standart *input*-u üçün *handle* (tutacaq) rolunu oynayır.

Sonra `.read_line(&mut guess)` sətri istifadəçidən məlumat almaq üçün standart
*input* *handle* üzərində [`read_line`][read_line]<!--
ignore --> metodunu
çağırır. Həmçinin `read_line`-a `&mut guess` arqumentini ötürürük ki, metod
istifadəçinin daxil etdiyi məlumatı hansı sətirdə saxlayacağını bilsin.
`read_line`-ın bütün işi istifadəçinin standart *input*-a yazdığı hər şeyi
götürüb sətrə əlavə etməkdir (sətrin məzmununu silmədən). Ona görə də həmin
sətri arqument kimi ötürürük. Metod sətrin məzmununu dəyişə bilsin deyə, sətir
arqumenti *mutable* olmalıdır.

`&` bu arqumentin *istinad* (reference) olduğunu göstərir. İstinadlar
kodunuzun bir neçə hissəsinə eyni dataya müraciət etmək imkanı verir və bunun
üçün həmin datanı yaddaşda dəfələrlə təkrarlamaq lazım olmur. İstinadlar
mürəkkəb xüsusiyyətdir və Rust-ın əsas üstünlüklərindən biri istinadlardan
istifadənin nə qədər təhlükəsiz və asan olmasıdır. Bu proqramı bitirmək üçün
bu detalların çoxunu bilməyinizə ehtiyac yoxdur. Hələlik bunu bilmək kifayətdir:
dəyişənlər kimi, istinadlar da başqa göstəriş verilmədikdə *immutable* olur. Ona
görə də istinadı *mutable* etmək üçün `&guess` deyil, `&mut guess` yazmalısınız.
(4-cü fəsildə istinadlar daha ətraflı izah olunacaq.)

<!-- Old headings. Do not remove or links may break. -->

<a id="handling-potential-failure-with-the-result-type"></a>

### `Result` ilə mümkün xətaların emalı

Hələ də bu kod sətri üzərində işləyirik. İndi mətnin üçüncü sətrindən
danışırıq, amma diqqət edin ki, o, hələ də tək bir məntiqi kod sətrinin
hissəsidir. Növbəti hissə bu metoddur:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

Bu kodu belə də yaza bilərdik:

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

Lakin uzun sətri oxumaq çətindir, ona görə də onu bölmək daha yaxşıdır.
`.method_name()` sintaksisi ilə metod çağırarkən uzun sətirləri bölmək üçün
yeni sətrə keçmək və əlavə boşluqlar qoymaq çox vaxt ağıllı seçimdir. İndi bu
sətrin nə etdiyini müzakirə edək.

Əvvəl qeyd etdiyimiz kimi, `read_line` istifadəçinin daxil etdiyi hər şeyi ona
ötürdüyümüz sətrə yazır, amma eyni zamanda `Result` dəyəri qaytarır.
[`Result`][result]<!--
ignore --> bir [*enum*-dur][enums]<!-- ignore -->.
*Enum* bir neçə mümkün vəziyyətdən birində ola bilən tipdir. Hər mümkün
vəziyyətə _variant_ deyirik.

[6-cı fəsildə][enums]<!-- ignore --> *enum*-lardan daha ətraflı danışacağıq.
Bu `Result` tiplərinin məqsədi xətanın emalı üçün lazım olan məlumatı
saxlamaqdır.

`Result`-ın variantları `Ok` və `Err`-dir. `Ok` variantı əməliyyatın uğurlu
olduğunu bildirir və uğurla generasiya olunmuş dəyəri saxlayır. `Err` variantı
əməliyyatın uğursuz olduğunu bildirir və əməliyyatın necə və ya nə üçün uğursuz
olduğu barədə məlumat saxlayır.

İstənilən tipin dəyərləri kimi, `Result` tipinin dəyərlərinin də onlar üçün
təyin olunmuş metodları var. `Result` instansiyasının çağıra biləcəyiniz
[`expect` metodu][expect]<!-- ignore --> var. `Result`-ın bu instansiyası
`Err` dəyəridirsə, `expect` proqramın çökməsinə səbəb olacaq və `expect`-ə
arqument kimi ötürdüyünüz mesajı göstərəcək. `read_line` metodu `Err`
qaytarırsa, bu, çox güman ki, əməliyyat sisteminin özündən gələn xətanın
nəticəsidir. `Result`-ın bu instansiyası `Ok` dəyəridirsə, `expect` `Ok`-un
saxladığı qaytarılan dəyəri (return value) götürüb sizə yalnız həmin dəyəri
qaytaracaq ki, ondan istifadə edə biləsiniz. Bu halda həmin dəyər istifadəçinin
daxil etdiyi məlumatın bayt sayıdır.

`expect`-i çağırmasanız, proqram kompilyasiya olunacaq, amma xəbərdarlıq
alacaqsınız:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust xəbərdarlıq edir ki, `read_line`-ın qaytardığı `Result` dəyərindən
istifadə etməmisiniz, yəni proqram mümkün xətanı emal etməyib.

Xəbərdarlığı aradan qaldırmağın düzgün yolu xətanı emal edən kod yazmaqdır.
Amma bizim halda problem yarananda sadəcə proqramı çökdürmək istəyirik, ona görə
də `expect`-dən istifadə edə bilərik. Bərpa olunan xətalarla (recoverable errors) işləməyi
[9-cu fəsildə][recover]<!-- ignore --> öyrənəcəksiniz.

### `println!` placeholder-ləri ilə dəyərləri ekrana çıxarmaq

Bağlayan fiqurlu mötərizədən başqa, indiyədək yazdığımız kodda müzakirə
ediləcək yalnız bir sətir qalıb:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

Bu sətir indi istifadəçinin daxil etdiyi məlumatı saxlayan sətri ekrana
çıxarır. `{}` fiqurlu mötərizələri *placeholder*-dir (yer tutucu): `{}`-i
dəyəri yerində saxlayan kiçik xərçəng qısqacları kimi təsəvvür edin. Dəyişənin
dəyərini ekrana çıxararkən dəyişənin adını fiqurlu mötərizələrin içinə yaza
bilərsiniz. İfadənin hesablanmasının nəticəsini çıxarmaq üçün isə format
sətrinə boş fiqurlu mötərizələr qoyun. Format sətrindən sonra vergüllə
ayrılmış ifadələr yazın: onlar eyni ardıcıllıqla boş *placeholder*-lərin
yerinə çıxarılacaq. Bir `println!` çağırışında dəyişəni və ifadənin nəticəsini
çıxarmaq belə görünür:

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

Bu kod `x = 5 and y + 2 = 12` çıxaracaq.

### Birinci hissəni test etmək

Ədəd tapma oyununun birinci hissəsini test edək. Onu `cargo run` ilə işə
salın:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

Bu mərhələdə oyunun birinci hissəsi hazırdır: klaviaturadan *input* alırıq və
sonra onu ekrana çıxarırıq.

## Gizli ədəd generasiya etmək

Sonra istifadəçinin tapmağa çalışacağı gizli ədədi generasiya etməliyik.
Oyunu bir neçə dəfə oynamaq maraqlı olsun deyə, gizli ədəd hər dəfə fərqli
olmalıdır. Oyun çox çətin olmasın deyə, 1 ilə 100 arasında təsadüfi ədəddən
istifadə edəcəyik. Rust-ın standart kitabxanasında hələ təsadüfi ədəd
generasiya etmək imkanı yoxdur. Lakin Rust komandası bu imkanı verən
[`rand` *crate*-ini][randcrate] təqdim edir.

<!-- Old headings. Do not remove or links may break. -->
<a id="using-a-crate-to-get-more-functionality"></a>

### Crate ilə yeni imkanlar əlavə etmək

Xatırladaq ki, *crate* Rust mənbə kodu fayllarından ibarət kolleksiyadır.
İndiyədək *build* etdiyimiz layihə binar *crate*-dir, yəni icra olunan fayldır.
`rand` *crate*-i isə kitabxana *crate*-idir: onun tərkibində başqa proqramlarda
istifadə üçün nəzərdə tutulmuş kod var və onu ayrıca icra etmək mümkün deyil.

Cargo-nun ən güclü tərəfi xarici *crate*-lərlə işi təşkil etməsidir. `rand`-dan
istifadə edən kod yazmazdan əvvəl _Cargo.toml_ faylını dəyişib `rand`
*crate*-ini asılılıq (dependency) kimi əlavə etməliyik. Həmin faylı indi açın və
Cargo-nun sizin üçün yaratdığı `[dependencies]` bölmə başlığının altına, faylın
sonuna aşağıdakı sətri əlavə edin. `rand`-ı dəqiq burada göstərdiyimiz kimi, bu
versiya nömrəsi ilə yazın; əks halda bu təlimatdakı kod nümunələri işləməyə
bilər:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Fayl adı: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

_Cargo.toml_ faylında başlıqdan sonra gələn hər şey həmin bölməyə aiddir və
bölmə başqa bölmə başlayana qədər davam edir. `[dependencies]` bölməsində
Cargo-ya layihənizin hansı xarici *crate*-lərdən asılı olduğunu və həmin
*crate*-lərin hansı versiyalarının lazım olduğunu bildirirsiniz. Bu halda
`rand` *crate*-ini `0.10.1` semantik versiyası ilə göstəririk. Cargo
[Semantik Versiyalaşdırma (Semantic Versioning)][semver]<!-- ignore -->
standartını başa düşür. Bəzən _SemVer_ adlanan bu standart versiya
nömrələrinin necə yazılacağını müəyyən edir. `0.10.1` yazılışı əslində
`^0.10.1`-in qısa formasıdır və ən azı 0.10.1, lakin 0.11.0-dan aşağı olan
istənilən versiya deməkdir.

Cargo hesab edir ki, bu versiyaların açıq (public) API-si 0.10.1 versiyası
ilə uyğundur. Bu yazılış sayəsində bu fəsildəki kodla
hələ də kompilyasiya olunan ən son düzəliş (patch) versiyasını alacaqsınız.
0.11.0 və daha yeni versiyaların API-sinin aşağıdakı nümunələrdəki ilə eyni
olacağına zəmanət yoxdur.

İndi kodda heç nə dəyişmədən layihəni Nümunə 2-2-də göstərildiyi kimi *build*
edək.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<Listing number="2-2" caption="`rand` *crate*-ini asılılıq kimi əlavə etdikdən sonra `cargo build`-in ekrana çıxardığı mətn">

```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```

</Listing>

Fərqli versiya nömrələri (amma SemVer sayəsində onların hamısı kodla uyğun
olacaq!) və fərqli sətirlər (əməliyyat sistemindən asılı olaraq) görə
bilərsiniz; sətirlərin ardıcıllığı da fərqli ola bilər.

Xarici asılılıq əlavə etdikdə Cargo həmin asılılığın ehtiyac duyduğu hər şeyin
ən son versiyalarını *reyestrdən* (registry) götürür. Reyestr
[Crates.io][cratesio] saytındakı datanın surətidir. Rust ekosistemindəki
insanlar öz açıq mənbəli Rust layihələrini başqalarının istifadəsi üçün
Crates.io-da yerləşdirirlər.

Reyestri yenilədikdən sonra Cargo `[dependencies]` bölməsini yoxlayır və orada
sadalanan, hələ yüklənməmiş bütün *crate*-ləri yükləyir. Bu halda asılılıq kimi
yalnız `rand`-ı göstərsək də, Cargo `rand`-ın işləməsi üçün lazım olan başqa
*crate*-ləri də yüklədi. *Crate*-ləri yüklədikdən sonra Rust onları kompilyasiya
edir, sonra isə asılılıqlar artıq hazır olduğu üçün layihənin özünü
kompilyasiya edir.

Heç nə dəyişmədən dərhal `cargo build`-i yenidən işə salsanız, `Finished`
sətrindən başqa ekranda heç nə görməyəcəksiniz. Cargo bilir ki, asılılıqları
artıq yükləyib kompilyasiya edib, siz də _Cargo.toml_ faylında onlarla bağlı heç
nə dəyişməmisiniz. Cargo həmçinin bilir ki, kodunuzda da heç nə dəyişməmisiniz,
ona görə də onu da yenidən kompilyasiya etmir. Görəcək işi olmadığı üçün sadəcə
işini bitirir.

_src/main.rs_ faylını açıb kiçik bir dəyişiklik etsəniz, sonra onu yadda
saxlayıb yenidən *build* etsəniz, ekranda yalnız iki sətir görəcəksiniz:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

Bu sətirlər göstərir ki, Cargo *build*-i yalnız _src/main.rs_ faylındakı kiçik
dəyişikliyinizə görə yeniləyir. Asılılıqlarınız dəyişməyib, ona görə də Cargo
onlar üçün artıq yüklədiyi və kompilyasiya etdiyi nəticələrdən yenidən istifadə
edə biləcəyini bilir.

<!-- Old headings. Do not remove or links may break. -->
<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>

#### Təkrarlana bilən build-ləri təmin etmək

Cargo-da elə bir mexanizm var ki, siz və ya başqası kodunuzu hər dəfə *build*
edəndə eyni nəticəni alırsınız: siz başqa cür göstəriş verənə qədər Cargo
yalnız göstərdiyiniz asılılıq versiyalarından istifadə edəcək. Məsələn, tutaq
ki, gələn həftə `rand` *crate*-inin 0.10.2 versiyası çıxır. Bu versiyada vacib
bir baq düzəldilib, amma o, həm də kodunuzu sındıran yeni bir problem gətirir.
Belə hallar üçün Rust `cargo build`-i ilk dəfə işə saldığınız zaman
_Cargo.lock_ faylını yaradır. Ona görə də bu fayl artıq _guessing_game_
direktoriyasında var.

Layihəni ilk dəfə *build* edəndə Cargo şərtlərə uyğun gələn bütün asılılıq
versiyalarını müəyyən edir və onları _Cargo.lock_ faylına yazır. Gələcəkdə
layihəni *build* edəndə Cargo _Cargo.lock_ faylının mövcud olduğunu görəcək və
versiyaları yenidən müəyyən etmək əvəzinə orada göstərilən versiyalardan
istifadə edəcək. Beləliklə, təkrarlana bilən *build* avtomatik əldə olunur.
Başqa sözlə, _Cargo.lock_ faylı sayəsində layihəniz siz özünüz açıq şəkildə
yeniləyənə qədər 0.10.1 versiyasında qalacaq. _Cargo.lock_ faylı təkrarlana
bilən *build*-lər üçün vacib olduğu üçün çox vaxt layihənizdəki qalan kodla
birlikdə versiya nəzarəti sisteminə əlavə olunur.

#### Crate-i yeni versiyaya yeniləmək

*Crate*-i _həqiqətən_ yeniləmək istədikdə Cargo-nun `update` komandasından
istifadə edə bilərsiniz. Bu komanda _Cargo.lock_ faylını nəzərə almır və
_Cargo.toml_ faylındakı tələblərinizə uyğun gələn ən son versiyaları müəyyən
edir. Sonra Cargo həmin versiyaları _Cargo.lock_ faylına yazır. `update`
olmadan isə Cargo yalnız 0.10.1-dən böyük və 0.11.0-dan kiçik versiyaları
axtarır. `rand` *crate*-inin iki yeni versiyası, 0.10.2 və 0.999.0 çıxsaydı,
`cargo update` işə saldıqda bunu görərdiniz:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo 0.999.0 versiyasını nəzərə almır. Bu zaman _Cargo.lock_ faylınızda da
dəyişiklik görərdiniz: indi istifadə etdiyiniz `rand` *crate*-inin versiyası
0.10.2-dir. `rand`-ın 0.999.0 versiyasından və ya 0.999._x_ seriyasındakı
istənilən versiyadan istifadə etmək üçün _Cargo.toml_ faylını belə dəyişməli
olardınız (amma bu dəyişikliyi həqiqətən etməyin, çünki növbəti nümunələr
`rand` 0.10 istifadə etdiyinizi güman edir):

```toml
[dependencies]
rand = "0.999.0"
```

Növbəti dəfə `cargo build` işə saldıqda Cargo mövcud *crate*-lərin reyestrini
yeniləyəcək və `rand` tələblərinizi göstərdiyiniz yeni versiyaya uyğun olaraq
yenidən qiymətləndirəcək.

[Cargo][doccargo]<!-- ignore --> və [onun ekosistemi][doccratesio]<!-- ignore -->
haqqında deyiləsi daha çox şey var; onları 14-cü fəsildə müzakirə edəcəyik.
Hələlik bilməyiniz lazım olan bu qədərdir. Cargo kitabxanalardan təkrar
istifadəni çox asanlaşdırdığı üçün Rust proqramçıları bir neçə paketdən yığılan
kiçik layihələr yaza bilirlər.

### Təsadüfi ədəd generasiya etmək

Gəlin tapılacaq ədədi generasiya etmək üçün `rand`-dan istifadə etməyə
başlayaq. Növbəti addım Nümunə 2-3-də göstərildiyi kimi _src/main.rs_ faylını
yeniləməkdir.

<Listing number="2-3" file-name="src/main.rs" caption="Təsadüfi ədəd generasiya etmək üçün kod əlavə edirik">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```

</Listing>

Əvvəlcə `use rand::prelude::*;` sətrini əlavə edirik. `prelude` modulunda
`rand` *crate*-inin ən çox istifadə olunan hissələri var, `use` isə bu
elementləri proqramımızın əhatə dairəsində əlçatan edir.

Sonra ortaya iki sətir əlavə edirik. Birinci sətirdə `rand::rng` funksiyasını
çağırırıq. Bu funksiya istifadə edəcəyimiz konkret təsadüfi ədəd generatorunu
qaytarır. Bu generator cari icra axınına (thread) lokaldır və onun başlanğıc
dəyərini (seed) əməliyyat sistemi verir. Sonra təsadüfi ədəd generatorunda
`random_range` metodunu çağırırıq. Bu metod `RngExt` *trait*-ində təyin olunub.
`RngExt` `rand::prelude` modulunun bir hissəsidir və biz onu `use
rand::prelude::*;` bəyanatı ilə əhatə dairəsinə gətirmişik. `random_range`
metodu arqument kimi diapazon ifadəsi qəbul edir və həmin diapazonda təsadüfi
ədəd generasiya edir. Burada istifadə etdiyimiz diapazon ifadəsi `start..=end`
formasındadır və aşağı və yuxarı sərhədləri də əhatə edir. Ona görə də 1 ilə
100 arasında ədəd istəmək üçün `1..=100` yazmalıyıq.

> Qeyd: Bir *crate*-dən hansı elementləri əhatə dairəsinə gətirməli, hansı
> metod və funksiyaları çağırmalı olduğunuzu öz-özünə bilməyəcəksiniz. Ona görə
> də hər *crate*-in istifadə təlimatı olan dokumentasiyası var. Cargo-nun başqa
> bir gözəl xüsusiyyəti də budur: `cargo doc --open` komandası bütün
> asılılıqlarınızın dokumentasiyasını lokal olaraq *build* edib brauzerinizdə
> açır. Məsələn, `rand` *crate*-inin digər imkanları ilə maraqlanırsınızsa,
> `cargo doc --open` işə salın və soldakı yan paneldə `rand` üzərinə klikləyin.

İkinci yeni sətir gizli ədədi ekrana çıxarır. Proqram üzərində işləyərkən onu
test etmək üçün bu faydalıdır, amma son versiyadan bu sətri siləcəyik. Proqram
işə düşən kimi cavabı ekrana çıxarırsa, bu, elə də oyun sayılmaz!

Proqramı bir neçə dəfə işə salın:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

Hər dəfə fərqli təsadüfi ədəd almalısınız və onların hamısı 1 ilə 100 arasında
olmalıdır. Xəbərdarlıqlar görsəniz, onlara məhəl qoymaya bilərsiniz. Xəta
alsanız, *Cargo.toml* faylınızda `rand = "0.10.1"` olduğunu yoxlayın, çünki
`rand`-ın gələcək versiyalarının API-si fərqli ola bilər; `0.10` seriyasındakı
istənilən versiya isə bu fəsildəki kodla işləməlidir.

## Təxmini gizli ədədlə müqayisə etmək

İstifadəçinin daxil etdiyi məlumatı və təsadüfi ədədi əldə etdikdən sonra artıq
onları müqayisə edə bilərik. Bu addım Nümunə 2-4-də göstərilib. Diqqət edin ki,
bu kod hələ kompilyasiya olunmayacaq; səbəbini aşağıda izah edəcəyik.

<Listing number="2-4" file-name="src/main.rs" caption="İki ədədin müqayisəsindən qaytarıla bilən dəyərlərin emalı">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```

</Listing>

Əvvəlcə daha bir `use` bəyanatı əlavə edib standart kitabxanadan
`std::cmp::Ordering` adlı tipi əhatə dairəsinə gətiririk. `Ordering` tipi də
*enum*-dur və onun `Less`, `Greater` və `Equal` variantları var. İki dəyəri
müqayisə etdikdə mümkün olan üç nəticə bunlardır.

Sonra aşağıya `Ordering` tipindən istifadə edən beş yeni sətir əlavə edirik.
`cmp` metodu iki dəyəri müqayisə edir və müqayisə oluna bilən istənilən şey
üzərində çağırıla bilər. O, müqayisə etmək istədiyiniz şeyə istinad qəbul edir:
burada `guess`-i `secret_number` ilə müqayisə edir. Sonra `use` bəyanatı ilə
əhatə dairəsinə gətirdiyimiz `Ordering` *enum*-unun variantlarından birini
qaytarır. Növbəti addımı müəyyən etmək üçün [`match`][match]<!-- ignore -->
ifadəsindən istifadə edirik. Bu ifadə `cmp`-nin `guess` və `secret_number`
dəyərləri ilə çağırılması nəticəsində `Ordering`-in hansı variantının
qaytarıldığına baxır.

`match` ifadəsi *qollardan* (arms) ibarətdir. Qolda uyğunluğu yoxlanılacaq
_şablon_ və `match`-ə verilən dəyər həmin şablona uyğun gəldikdə icra olunacaq
kod olur. Rust `match`-ə verilən dəyəri götürür və növbə ilə hər qolun
şablonuna baxır. Şablonlar və `match` konstruksiyası Rust-ın güclü
xüsusiyyətləridir: onlar kodunuzun qarşılaşa biləcəyi müxtəlif vəziyyətləri
ifadə etməyə imkan verir və onların hamısını emal etdiyinizə əmin olur. Bu
xüsusiyyətlər müvafiq olaraq 6-cı və 19-cu fəsillərdə ətraflı izah olunacaq.

Burada istifadə etdiyimiz `match` ifadəsi üzərində bir nümunəyə baxaq. Tutaq
ki, istifadəçi 50 təxmin edib, bu dəfə təsadüfi generasiya olunmuş gizli ədəd
isə 38-dir.

Kod 50-ni 38 ilə müqayisə etdikdə `cmp` metodu `Ordering::Greater` qaytaracaq,
çünki 50 ədədi 38-dən böyükdür. `match` ifadəsi `Ordering::Greater` dəyərini
alır və hər qolun şablonunu yoxlamağa başlayır. O, birinci qolun şablonuna,
`Ordering::Less`-ə baxır və görür ki, `Ordering::Greater` dəyəri
`Ordering::Less`-ə uyğun gəlmir. Ona görə də həmin qoldakı kodu nəzərə almır və
növbəti qola keçir. Növbəti qolun şablonu `Ordering::Greater`-dir və bu şablon
`Ordering::Greater`-ə _həqiqətən_ uyğun gəlir! Həmin qoldakı kod icra olunacaq
və ekrana `Too big!` çıxaracaq. `match` ifadəsi ilk uğurlu uyğunluqdan sonra
bitir, ona görə də bu ssenaridə sonuncu qola baxmayacaq.

Lakin Nümunə 2-4-dəki kod hələ kompilyasiya olunmayacaq. Gəlin yoxlayaq:

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

Xəta mesajının əsas hissəsi deyir ki, _tiplər uyğun gəlmir_. Rust-ın güclü, statik tip sistemi var. Bununla belə, Rust-da tip
çıxarışı (type inference) da var. `let mut guess = String::new()` yazdıqda Rust
`guess`-in `String` olmalı olduğunu özü müəyyən edə bildi və bizi tipi yazmağa
məcbur etmədi. `secret_number` isə ədəd tipidir. Rust-ın bir neçə ədəd tipi 1
ilə 100 arasında dəyər saxlaya bilər: 32 bitlik ədəd olan `i32`, işarəsiz
(unsigned) 32 bitlik ədəd olan `u32`, 64 bitlik ədəd olan `i64` və başqaları.
Başqa göstəriş verilmədikdə Rust `i32` seçir. Başqa yerdə Rust-ın fərqli ədəd
tipi müəyyən etməsinə səbəb olacaq tip məlumatı əlavə etməsəniz,
`secret_number`-in tipi `i32` olacaq. Xətanın səbəbi Rust-ın sətirlə ədəd
tipini müqayisə edə bilməməsidir.

Nəticədə proqramın *input* kimi oxuduğu `String`-i ədəd tipinə çevirmək
istəyirik ki, onu gizli ədədlə ədəd kimi müqayisə edə bilək. Bunun üçün `main`
funksiyasının gövdəsinə bu sətri əlavə edirik:

<span class="filename">Fayl adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

Həmin sətir budur:

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

`guess` adlı dəyişən yaradırıq. Bəs proqramda artıq `guess` adlı dəyişən
yoxdurmu? Var, amma Rust bizə `guess`-in əvvəlki dəyərini yeni dəyərlə “kölgədə
qoymağa” imkan verir. Bu, _shadowing_ (kölgələmə) adlanır. _Shadowing_ sayəsində
iki ayrı dəyişən, məsələn, `guess_str` və `guess` yaratmaq məcburiyyətində
qalmırıq və `guess` adından təkrar istifadə edə bilirik. Bunu
[3-cü fəsildə][shadowing]<!-- ignore --> daha ətraflı izah edəcəyik. Hələlik
bilin ki, bu imkandan çox vaxt dəyəri bir tipdən başqa tipə çevirmək istədikdə
istifadə olunur.

Bu yeni dəyişəni `guess.trim().parse()` ifadəsinə bağlayırıq. İfadədəki
`guess` daxil edilən məlumatı sətir kimi saxlayan ilkin `guess` dəyişənidir.
`String` instansiyası üzərində çağırılan `trim` metodu əvvəldəki və sondakı
bütün boşluq simvollarını silir. Sətri yalnız ədədi data saxlaya bilən `u32`-yə
çevirməzdən əvvəl bunu etməliyik. İstifadəçi təxminini daxil etmək və
`read_line`-ı tamamlamaq üçün <kbd>enter</kbd> düyməsini basmalıdır. Bu da
sətrə yeni sətir simvolu əlavə edir. Məsələn, istifadəçi <kbd>5</kbd> yazıb
<kbd>enter</kbd> basırsa, `guess` belə görünür: `5\n`. `\n` “yeni sətir”
deməkdir. (Windows-da <kbd>enter</kbd> basdıqda karetka qayıdışı (carriage
return) və yeni sətir simvolu, `\r\n` əlavə olunur.) `trim` metodu `\n` və ya
`\r\n` simvollarını silir və nəticədə yalnız `5` qalır.

[Sətirlərin `parse` metodu][parse]<!-- ignore --> sətri başqa tipə çevirir.
Burada ondan sətri ədədə çevirmək üçün istifadə edirik. `let guess: u32`
yazaraq Rust-a istədiyimiz dəqiq ədəd tipini bildirməliyik. `guess`-dən sonrakı
iki nöqtə (`:`) Rust-a dəyişənin tipini annotasiya edəcəyimizi bildirir.
Rust-ın bir neçə hazır ədəd tipi var; burada gördüyünüz `u32` işarəsiz, 32
bitlik tam ədəddir. Kiçik müsbət ədəd üçün bu, yaxşı defolt seçimdir. Digər
ədəd tiplərini [3-cü fəsildə][integers]<!-- ignore --> öyrənəcəksiniz.

Bundan əlavə, bu nümunə proqramdakı `u32` annotasiyası və `secret_number` ilə
müqayisə o deməkdir ki, Rust `secret_number`-in də `u32` olmalı olduğunu
müəyyən edəcək. Beləliklə, indi müqayisə eyni tipli iki dəyər arasında
aparılacaq!

`parse` metodu yalnız məntiqi olaraq ədədə çevrilə bilən simvollar üzərində
işləyir, ona görə də asanlıqla xətaya səbəb ola bilər. Məsələn, sətirdə `A👍%`
olsaydı, onu ədədə çevirmək mümkün olmazdı. Uğursuz ola biləcəyi üçün `parse`
metodu da, `read_line` metodu kimi, `Result` tipi qaytarır (bunu əvvəl
[“`Result` ilə mümkün xətaların emalı”](#result-ilə-mümkün-xətaların-emalı)<!-- ignore -->
bölməsində müzakirə etmişdik). Bu `Result`-ı da eyni şəkildə, yenə `expect`
metodundan istifadə edərək emal edəcəyik. `parse` sətirdən ədəd yarada
bilmədiyi üçün `Result`-ın `Err` variantını qaytarsa, `expect` çağırışı oyunu
çökdürəcək və ona verdiyimiz mesajı ekrana çıxaracaq. `parse` sətri uğurla
ədədə çevirə bilsə, `Result`-ın `Ok` variantını qaytaracaq, `expect` isə `Ok`
dəyərindən bizə lazım olan ədədi qaytaracaq.

İndi proqramı işə salaq:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

Əla! Təxmindən əvvəl boşluqlar əlavə olunsa da, proqram yenə də istifadəçinin
76 təxmin etdiyini başa düşdü. Müxtəlif *input*-larda proqramın davranışını
yoxlamaq üçün onu bir neçə dəfə işə salın: ədədi düzgün tapın, çox böyük ədəd
deyin və çox kiçik ədəd deyin.

Oyunun böyük hissəsi artıq işləyir, amma istifadəçi yalnız bir dəfə təxmin edə
bilir. Gəlin dövr (loop) əlavə edərək bunu dəyişək!

## Dövr ilə bir neçə təxminə imkan vermək

`loop` açar sözü (keyword) sonsuz dövr yaradır. İstifadəçilərə ədədi tapmağa
daha çox şans vermək üçün dövr əlavə edəcəyik:

<span class="filename">Fayl adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

Gördüyünüz kimi, təxmin sorğusundan başlayaraq hər şeyi dövrün içinə keçirdik.
Dövrün içindəki sətirlərin hər birini dörd boşluq daha içəri çəkməyi unutmayın
və proqramı yenidən işə salın. Proqram indi sonsuza qədər yeni təxmin
istəyəcək və bu, əslində yeni problem yaradır. Deyəsən, istifadəçi oyundan çıxa
bilmir!

İstifadəçi həmişə <kbd>ctrl</kbd>-<kbd>C</kbd> klaviatura qısayolu ilə
proqramı dayandıra bilər. Amma bu doymaq bilməyən canavardan qurtulmağın başqa
yolu da var. [“Təxmini gizli ədədlə müqayisə etmək”](#təxmini-gizli-ədədlə-müqayisə-etmək)<!-- ignore -->
bölməsində `parse`-dan danışarkən qeyd etdiyimiz kimi, istifadəçi ədəd olmayan
cavab daxil etsə, proqram çökəcək. İstifadəçiyə oyundan çıxmaq imkanı vermək
üçün bundan yararlana bilərik:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

`quit` yazdıqda oyun bitir, amma gördüyünüz kimi, ədəd olmayan istənilən başqa
*input* da eyni nəticəni verir. Bunu ən azı ideal hesab etmək olmaz; biz
istəyirik ki, düzgün ədəd tapıldıqda da oyun dayansın.

### Düzgün təxmindən sonra oyundan çıxmaq

İstifadəçi qalib gəldikdə oyunun bitməsi üçün `break` bəyanatı əlavə edək:

<span class="filename">Fayl adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

`You win!` sətrindən sonra `break` sətrini əlavə etdikdə istifadəçi gizli ədədi
düzgün tapanda proqram dövrdən çıxır. Dövrdən çıxmaq həm də proqramdan çıxmaq
deməkdir, çünki dövr `main` funksiyasının son hissəsidir.

### Yanlış input-un emalı

Oyunun davranışını daha da yaxşılaşdıraq: istifadəçi ədəd olmayan bir şey
daxil etdikdə proqram çökməsin, oyun bu *input*-u nəzərə almasın və istifadəçi
təxmin etməyə davam edə bilsin. Bunun üçün `guess`-in `String`-dən `u32`-yə
çevrildiyi sətri Nümunə 2-5-də göstərildiyi kimi dəyişək.

<Listing number="2-5" file-name="src/main.rs" caption="Ədəd olmayan təxmini nəzərə almayıb proqramı çökdürmək əvəzinə yeni təxmin istəmək">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```

</Listing>

Xəta baş verəndə proqramı çökdürmək əvəzinə xətanı emal etmək üçün `expect`
çağırışını `match` ifadəsi ilə əvəz edirik. Xatırlayın ki, `parse` `Result`
tipi qaytarır, `Result` isə `Ok` və `Err` variantları olan *enum*-dur. Burada
`cmp` metodunun qaytardığı `Ordering` nəticəsi ilə etdiyimiz kimi, `match`
ifadəsindən istifadə edirik.

`parse` sətri uğurla ədədə çevirə bilsə, alınan ədədi saxlayan `Ok` dəyəri
qaytaracaq. Həmin `Ok` dəyəri birinci qolun şablonuna uyğun gələcək və `match`
ifadəsi sadəcə `parse`-ın yaratdığı və `Ok` dəyərinin içinə qoyduğu `num`
dəyərini qaytaracaq. Həmin ədəd məhz istədiyimiz yerə, yaratdığımız yeni
`guess` dəyişəninə düşəcək.

`parse` sətri ədədə çevirə _bilməsə_, xəta haqqında daha çox məlumat saxlayan
`Err` dəyəri qaytaracaq. `Err` dəyəri birinci `match` qolundakı `Ok(num)`
şablonuna uyğun gəlmir, amma ikinci qoldakı `Err(_)` şablonuna uyğun gəlir.
Alt xətt, `_`, hər şeyə uyğun gələn dəyərdir; bu nümunədə deyirik ki, içində
hansı məlumat olmasından asılı olmayaraq, bütün `Err` dəyərlərinə uyğun gəlmək
istəyirik. Beləliklə, proqram ikinci qolun kodunu, `continue`-nu icra edəcək.
Bu, proqrama `loop`-un növbəti iterasiyasına keçməyi və yeni təxmin istəməyi
bildirir. Deməli, proqram əslində `parse`-ın qarşılaşa biləcəyi bütün xətaları
nəzərə almır!

İndi proqramdakı hər şey gözlənildiyi kimi işləməlidir. Gəlin yoxlayaq:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

Möhtəşəm! Son kiçik bir düzəlişlə ədəd tapma oyununu bitirəcəyik. Xatırlayın
ki, proqram hələ də gizli ədədi ekrana çıxarır. Bu, test üçün yaxşı idi, amma
oyunu korlayır. Gizli ədədi çıxaran `println!`-i silək. Nümunə 2-6-da son kod
göstərilib.

<Listing number="2-6" file-name="src/main.rs" caption="Ədəd tapma oyununun tam kodu">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```

</Listing>

Bu mərhələdə ədəd tapma oyununu uğurla yaratdınız. Təbriklər!

## Xülasə

Bu layihə sizi praktik yolla bir çox yeni Rust anlayışı ilə tanış etdi: `let`,
`match`, funksiyalar, xarici *crate*-lərdən istifadə və s. Növbəti bir neçə
fəsildə bu anlayışları daha ətraflı öyrənəcəksiniz. 3-cü fəsil dəyişənlər, data
tipləri və funksiyalar kimi əksər proqramlaşdırma dillərində olan anlayışları
əhatə edir və onlardan Rust-da necə istifadə olunduğunu göstərir. 4-cü fəsil
Rust-ı digər dillərdən fərqləndirən xüsusiyyəti, *ownership*-i (sahiblik)
araşdırır. 5-ci fəsildə strukturlar (struct) və metod sintaksisi müzakirə
olunur, 6-cı fəsil isə *enum*-ların necə işlədiyini izah edir.

[prelude]: ../std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: ../std/string/struct.String.html
[iostdin]: ../std/io/struct.Stdin.html
[read_line]: ../std/io/struct.Stdin.html#method.read_line
[result]: ../std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: ../std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: ../std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
