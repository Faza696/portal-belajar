# Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx — lembar 4 (Soal 6)

Visibilitas visible. Rentang gabungan A1:D1, A25:C25, A24:B24, A18:C18, A17:B17, A4:C4, A2:C2. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
A1 = SOAL 6: Peluang Kumulatif Binomial (Tepat & Setidaknya)
~~~

## Butir 02

~~~text
Baris 6
A6 = n
B6 = 5
~~~

## Butir 03

~~~text
Baris 7
A7 = p
B7 = 0.1
~~~

## Butir 04

~~~text
Baris 8
A8 = q = 1 − p
B8 = =1-B7 [cache: 0.9]
~~~

## Butir 05

~~~text
Baris 10
A10 = Jawaban a: tepat 1 sukses
~~~

## Butir 06

~~~text
Baris 11
A11 = (a) P(X) = C(n,X) · pˣ · qⁿ⁻ˣ
~~~

## Butir 07

~~~text
Baris 12
A12 = Rumus Binomial
~~~

## Butir 08

~~~text
Baris 13
A13 = C(5,1) = 5! / (1!·4!)
B13 = =FACT(B6)/(FACT(1)*FACT(B6-1)) [cache: 5]
~~~

## Butir 09

~~~text
Baris 14
A14 = P(X=1) = C · p¹ · q⁴
B14 = =B12*B7^1*B8^(B6-1) [cache: 0]
~~~

## Butir 10

~~~text
Baris 15
A15 = Fungsi Excel: BINOMDIST
B15 = =BINOMDIST(1,B6,B7,FALSE()) [cache: 0.32805]
~~~

## Butir 11

~~~text
Baris 17
A17 = Jawaban b: setidaknya 1 sukses
~~~

## Butir 12

~~~text
Baris 18
A18 = (b) P(X ≥ 1) = 1 − P(X = 0)  (Kejadian komplemen)
~~~

## Butir 13

~~~text
Baris 19
A19 = P(X=0) = C(5,0) · p⁰ · q⁵
B19 = =1*B7^0*B8^B6 [cache: 0.5904900000000002]
~~~

## Butir 14

~~~text
Baris 20
A20 = P(X≥1) = 1 − P(X=0)
B20 = =1-B18 [cache: 1]
~~~

## Butir 15

~~~text
Baris 21
A21 = Cek: 1 − BINOMDIST(0;...)
B21 = =1-BINOMDIST(0,B6,B7,FALSE()) [cache: 0.40951000000000004]
~~~

## Butir 16

~~~text
Baris 23
A23 = Kesimpulan
~~~

## Butir 17

~~~text
Baris 24
A24 = Peluang tepat 1 sukses = 0,32805 (32,8%).
~~~

## Butir 18

~~~text
Baris 25
A25 = Peluang setidaknya 1 sukses = 0,40951 (≈ 41,0%).
~~~

## Butir 19

~~~text
Gambar 1, jangkar baris 2 kolom 1 — lembar-04-gambar-01.png
~~~

## Butir 20

~~~text
Gambar 2, jangkar baris 12 kolom 1 — lembar-04-gambar-02.png
~~~
