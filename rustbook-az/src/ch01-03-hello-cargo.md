## Hello, Cargo!

Cargo Rust-ın *build* sistemi və paket meneceridir. Rust-çıların çoxu Rust
layihələrini idarə etmək üçün bu alətdən istifadə edir, çünki Cargo sizin
əvəzinizə bir çox işi görür: kodunuzu *build* edir, kodunuzun asılı olduğu
kitabxanaları yükləyir və həmin kitabxanaları *build* edir. (Kodunuzun ehtiyac
duyduğu kitabxanaları _asılılıqlar_ adlandırırıq.)

İndiyədək yazdığımız kimi ən sadə Rust proqramlarının heç bir asılılığı yoxdur.
“Hello, world!” layihəsini Cargo ilə *build* etsəydik, o, Cargo-nun yalnız
kodunuzu *build* edən hissəsindən istifadə edərdi. Daha mürəkkəb Rust proqramları
yazdıqca asılılıqlar əlavə edəcəksiniz və layihəyə Cargo ilə başlasanız,
asılılıq əlavə etmək xeyli asan olacaq.

Rust layihələrinin böyük əksəriyyəti Cargo ilə işlədiyi üçün kitabın qalan
hissəsi sizin də ondan istifadə etdiyinizi güman edir.
[“Quraşdırma”][installation]<!-- ignore --> bölməsində qeyd olunan rəsmi
quraşdırıcılardan istifadə etmisinizsə, Cargo artıq Rust ilə birlikdə
quraşdırılıb. Rust-ı başqa üsulla quraşdırmısınızsa, terminalınıza aşağıdakını
daxil edərək Cargo-nun quraşdırılıb-quraşdırılmadığını yoxlayın:

```console
$ cargo --version
```

Versiya nömrəsi görürsünüzsə, deməli, Cargo var! `command
not found` kimi xəta görürsünüzsə, Cargo-nu ayrıca necə quraşdıracağınızı
öyrənmək üçün quraşdırma üsulunuzun dokumentasiyasına baxın.

### Cargo ilə layihə yaratmaq

Gəlin Cargo ilə yeni layihə yaradaq və onun ilkin “Hello, world!” layihəmizdən
nə ilə fərqləndiyinə baxaq. _projects_ direktoriyanıza (və ya kodunuzu saxlamaq
qərarına gəldiyiniz yerə) qayıdın. Sonra istənilən əməliyyat sistemində
aşağıdakını işə salın:

```console
$ cargo new hello_cargo
$ cd hello_cargo
```

Birinci komanda _hello_cargo_ adlı yeni direktoriya və layihə yaradır.
Layihəmizi _hello_cargo_ adlandırdığımız üçün Cargo onun fayllarını eyni adlı
direktoriyada yaradır.

_hello_cargo_ direktoriyasına keçin və fayllara baxın. Cargo-nun bizim üçün iki
fayl və bir direktoriya yaratdığını görəcəksiniz: _Cargo.toml_ faylı və içində
_main.rs_ faylı olan _src_ direktoriyası.

Cargo həmçinin _.gitignore_ faylı ilə birlikdə yeni Git repozitoriyası yaradıb.
`cargo new` komandasını mövcud Git repozitoriyasının içində işə salsanız, Git
faylları yaradılmayacaq; bu davranışı `cargo new --vcs=git` istifadə edərək
dəyişə bilərsiniz.

> Qeyd: Git geniş yayılmış versiya nəzarəti sistemidir. `--vcs` *flag*-i ilə
> `cargo new`-un başqa versiya nəzarəti sistemindən istifadə etməsini və ya heç
> birindən istifadə etməməsini təyin edə bilərsiniz. Mövcud seçimləri görmək
> üçün `cargo new --help` komandasını işə salın.

_Cargo.toml_ faylını seçdiyiniz mətn redaktorunda açın. O, Nümunə 1-2-dəki
koda bənzəməlidir.

<Listing number="1-2" file-name="Cargo.toml" caption="`cargo new`-un yaratdığı *Cargo.toml* faylının məzmunu">

```toml
[package]
name = "hello_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```

</Listing>

Bu fayl Cargo-nun konfiqurasiya formatı olan
[_TOML_][toml]<!-- ignore --> (_Tom’s Obvious, Minimal Language_) formatındadır.

Birinci sətir, `[package]`, bölmə başlığıdır: o, sonrakı sətirlərin
paketi konfiqurasiya etdiyini bildirir. Bu fayla daha çox məlumat
əlavə etdikcə başqa bölmələr də əlavə edəcəyik.

Sonrakı üç sətir Cargo-nun proqramınızı kompilyasiya etmək üçün ehtiyac duyduğu
konfiqurasiya məlumatını təyin edir: ad, versiya və istifadə olunacaq Rust
buraxılışı. `edition` açarından [Əlavə E-də][appendix-e]<!-- ignore -->
danışacağıq.

Son sətir, `[dependencies]`, layihənizin asılılıqlarını sadalayacağınız
bölmənin başlanğıcıdır. Rust-da kod paketləri _crate_ adlanır. Bu layihədə
başqa *crate*-lər lazım olmayacaq; asılılıqlar bölməsindən 2-ci fəsildəki ilk
layihədə istifadə edəcəyik.

İndi _src/main.rs_ faylını açın və baxın:

<span class="filename">Fayl adı: src/main.rs</span>

```rust
fn main() {
    println!("Hello, world!");
}
```

Cargo sizin üçün eynilə Nümunə 1-1-də yazdığımız kimi “Hello, world!” proqramı
yaradıb! İndiyədək bizim layihə ilə Cargo-nun yaratdığı layihə arasındakı
fərqlər bunlardır: Cargo kodu _src_ direktoriyasına yerləşdirib və kök
direktoriyaya _Cargo.toml_ konfiqurasiya faylını əlavə edib.

Cargo mənbə fayllarınızın _src_ direktoriyasının içində olmasını gözləyir.
Layihənin kök direktoriyası yalnız README faylları, lisenziya məlumatı,
konfiqurasiya faylları və kodunuzla əlaqəsi olmayan digər şeylər üçündür.
Cargo-dan istifadə layihələrinizi səliqəli saxlamağa kömək edir.

“Hello, world!” layihəsində olduğu kimi layihəyə Cargo-suz başlamısınızsa, onu
sonradan Cargo layihəsinə çevirə bilərsiniz. Layihə kodunu _src_
direktoriyasına köçürün və uyğun _Cargo.toml_ faylı yaradın. Bunun ən asan üsulu
`cargo init` komandasıdır: o, _Cargo.toml_ faylını sizin üçün avtomatik
yaradacaq.

### Cargo layihəsinin build edilməsi və işə salınması

İndi “Hello, world!” proqramını Cargo ilə *build* edib işə saldıqda nəyin fərqli
olduğuna baxaq! _hello_cargo_ direktoriyanızda aşağıdakı komanda ilə
layihənizi *build* edin:

```console
$ cargo build
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 2.85 secs
```

Bu komanda icra olunan faylı cari direktoriyanızda deyil,
_target/debug/hello_cargo_ (Windows-da _target\debug\hello_cargo.exe_) ünvanında
yaradır. Cargo başqa göstəriş verilmədikdə *debug* *build*-i yaratdığı üçün
binar faylı _debug_ adlı direktoriyaya yerləşdirir. İcra olunan faylı bu komanda
ilə işə sala bilərsiniz:

```console
$ ./target/debug/hello_cargo # Windows-da: .\target\debug\hello_cargo.exe
Hello, world!
```

Hər şey qaydasındadırsa, terminala `Hello, world!` çıxmalıdır. `cargo
build` komandasını ilk dəfə işə saldıqda Cargo kök direktoriyada yeni fayl da
yaradır: _Cargo.lock_. Bu fayl layihənizdəki asılılıqların
dəqiq versiyalarını izləyir. Bu layihənin asılılıqları yoxdur, ona görə də fayl
demək olar ki, boşdur. Bu faylı heç vaxt əl ilə dəyişməli olmayacaqsınız; Cargo
onun məzmununu sizin üçün idarə edir.

Layihəni indicə `cargo build` ilə *build* edib, `./target/debug/hello_cargo` ilə
işə saldıq. Lakin `cargo run` komandası ilə kodu bir addımda həm kompilyasiya
edə, həm də işə sala bilərik:

```console
$ cargo run
    Finished dev [unoptimized + debuginfo] target(s) in 0.0 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

*Developer*-lərin çoxu `cargo run`-dan istifadə edir, çünki bu, əvvəlcə
`cargo build`-i işə salıb sonra binar faylın tam yolunu (path) yazmaqdan daha
rahatdır.

Diqqət edin ki, bu dəfə Cargo-nun `hello_cargo`-nu kompilyasiya etdiyini
bildirən mesajı görmədik. Cargo faylların dəyişmədiyini görəndə layihəni
yenidən *build* etmir, birbaşa binar faylı işə salır. Mənbə kodunuzu dəyişsəniz,
Cargo layihəni işə salmazdan əvvəl yenidən *build* edəcək və terminalda bunu
görəcəksiniz:

```console
$ cargo run
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.33 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Cargo həmçinin `cargo check` adlı komanda da təqdim edir. Bu komanda binar fayl
yaratmadan, sadəcə kodunuzun kompilyasiya olunduğuna əmin olmaq üçün onu tez
yoxlayır:

```console
$ cargo check
   Checking hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.32 secs
```

Bəs nə səbəbdən binar fayl istəməyə bilərik? Çox vaxt `cargo check` icra olunan
faylın yaradılması addımını buraxdığı üçün `cargo build`-dən xeyli sürətlidir.
Kod yazarkən işinizi tez-tez yoxlayırsınızsa, `cargo check` layihənin hələ də
kompilyasiya olunub-olunmadığını daha tez öyrənməyə imkan verəcək! Buna görə də
bir çox Rust-çı proqramını yazarkən onun kompilyasiya olunduğuna əmin olmaq üçün
vaxtaşırı `cargo check` işə salır. Sonra icra olunan fayldan istifadə etməyə
hazır olduqda `cargo build` işə salırlar.

Gəlin Cargo haqqında indiyədək öyrəndiklərimizi xülasə edək:

- `cargo new` ilə layihə yarada bilərik.
- `cargo build` ilə layihəni *build* edə bilərik.
- `cargo run` ilə layihəni bir addımda *build* edib işə sala bilərik.
- `cargo check` ilə binar fayl yaratmadan layihəni xətalara görə yoxlaya
  bilərik.
- Cargo *build* nəticəsini kodumuzla eyni direktoriyada deyil, _target/debug_
  direktoriyasında saxlayır.

Cargo-dan istifadənin əlavə üstünlüyü ondadır ki, hansı əməliyyat sistemində
işləməyinizdən asılı olmayaraq, komandalar eynidir. Ona görə də bundan sonra
Linux/macOS və Windows üçün ayrı-ayrı təlimatlar verməyəcəyik.

### Reliz üçün build

Layihəniz nəhayət reliz üçün hazır olduqda, onu optimizasiyalarla kompilyasiya
etmək üçün `cargo build --release` istifadə edə bilərsiniz. Bu komanda icra
olunan faylı _target/debug_ əvəzinə _target/release_ direktoriyasında yaradacaq.
Optimizasiyalar Rust kodunuzun daha sürətli işləməsini təmin edir, lakin onları
aktivləşdirmək proqramınızın kompilyasiya vaxtını uzadır. Buna görə iki fərqli
profil var. Biri proqram üzərində işlədiyiniz mərhələ üçündür: burada kodu
tez-tez və sürətlə yenidən *build* etmək istəyirsiniz. Digəri isə istifadəçiyə
verəcəyiniz son proqram üçündür: o, təkrar-təkrar *build* edilməyəcək və mümkün
qədər sürətli işləməlidir. Kodunuzun icra müddətini bençmark edirsinizsə, mütləq
`cargo build --release` işə salın və _target/release_ içindəki icra olunan fayl
ilə bençmark edin.

<!-- Old headings. Do not remove or links may break. -->
<a id="cargo-as-convention"></a>

### Cargo konvensiyalarından istifadə

Sadə layihələrdə Cargo-nun `rustc`-dən çox da üstünlüyü yoxdur, lakin
proqramlarınız mürəkkəbləşdikcə öz faydasını göstərəcək. Proqramlar bir neçə
fayldan ibarət olduqda və ya asılılığa ehtiyac duyduqda *build* prosesini
Cargo-ya həvalə etmək xeyli asandır.

`hello_cargo` layihəsi sadə olsa da, artıq Rust karyeranız boyu işlədəcəyiniz
real alətlərin çoxundan istifadə edir. Əslində, istənilən mövcud layihə üzərində
işləmək üçün bu komandalar kifayətdir: kodu Git ilə əldə edirsiniz, layihənin
direktoriyasına keçirsiniz və *build* edirsiniz:

```console
$ git clone example.org/someproject
$ cd someproject
$ cargo build
```

Cargo haqqında ətraflı məlumat üçün [onun dokumentasiyasına][cargo] baxın.

## Xülasə

Rust səyahətinizə artıq əla başlanğıc verdiniz! Bu fəsildə bunları öyrəndiniz:

- `rustup` ilə Rust-ın ən son stabil versiyasını quraşdırmaq.
- Rust-ı daha yeni versiyaya yeniləmək.
- Lokal quraşdırılmış dokumentasiyanı açmaq.
- Birbaşa `rustc` istifadə edərək, “Hello, world!” proqramı yazıb işə salmaq.
- Cargo konvensiyalarından istifadə edərək, yeni layihə yaradıb işə salmaq.

Rust kodunu oxumağa və yazmağa öyrəşmək üçün daha ciddi bir proqram hazırlamaq
vaxtı çatıb. Ona görə də 2-ci fəsildə ədəd tapma oyunu yazacağıq. Ümumi
proqramlaşdırma anlayışlarının Rust-da necə işlədiyini öyrənməklə başlamaq
istəyirsinizsə, 3-cü fəslə baxın, sonra 2-ci fəslə qayıdın.

[installation]: ch01-01-installation.html#quraşdırma
[toml]: https://toml.io
[appendix-e]: appendix-05-editions.html
[cargo]: https://doc.rust-lang.org/cargo/
