# Ownership anlayışı

*Ownership* (sahiblik) Rust-ın ən özünəməxsus xüsusiyyətidir və dilin qalan
hissəsinə dərin təsir göstərir. Onun sayəsində Rust zibil toplayıcı (garbage
collector) olmadan yaddaş təhlükəsizliyinə (memory safety) zəmanət verə bilir.
Ona görə də *ownership*-in necə işlədiyini başa düşmək vacibdir. Bu fəsildə
*ownership*-dən və onunla bağlı bir neçə xüsusiyyətdən danışacağıq: *borrowing*
(borc alma), dilimlər (slice) və Rust-ın datanı yaddaşda necə
yerləşdirməsi.
