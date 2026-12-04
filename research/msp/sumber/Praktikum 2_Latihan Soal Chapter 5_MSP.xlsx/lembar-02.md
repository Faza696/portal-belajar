# Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx — lembar 2 (Soal 2)

Visibilitas visible. Rentang gabungan A1:E1, A5:E5, A4:C4, A26:C26, A2:C2. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
A1 = SOAL 2: Varians dan Deviasi Standar Pelemparan 2 Koin
~~~

## Butir 02

~~~text
Baris 5
A5 = σ² = Σ [ (X − μ)² · P(X) ]      dan      σ = √σ²
~~~

## Butir 03

~~~text
Baris 6
A6 = Nilai harapan E(X) = μ
B6 = 1
~~~

## Butir 04

~~~text
Baris 8
A8 = Perhitungan Manual
~~~

## Butir 05

~~~text
Baris 9
A9 = X
B9 = P(X)
C9 = X − μ
D9 = (X − μ)²
E9 = (X − μ)² · P(X)
~~~

## Butir 06

~~~text
Baris 10
A10 = 0
B10 = 0.25
C10 = =A10-$B$6 [cache: -1]
D10 = =C10^2 [cache: 1]
E10 = =D10*B10 [cache: 0.25]
~~~

## Butir 07

~~~text
Baris 11
A11 = 1
B11 = 0.5
C11 = =A11-$B$6 [cache: 0]
D11 = =C11^2 [cache: 0]
E11 = =D11*B11 [cache: 0]
~~~

## Butir 08

~~~text
Baris 12
A12 = 2
B12 = 0.25
C12 = =A12-$B$6 [cache: 1]
D12 = =C12^2 [cache: 1]
E12 = =D12*B12 [cache: 0.25]
~~~

## Butir 09

~~~text
Baris 13
A13 = Total
B13 = =SUM(B10:B12) [cache: 1]
C13 = =SUM(C10:C12) [cache: 0]
D13 = =SUM(D10:D12) [cache: 2]
E13 = =SUM(E10:E12) [cache: 0.5]
~~~

## Butir 10

~~~text
Baris 15
A15 = Jawaban
~~~

## Butir 11

~~~text
Baris 16
A16 = Varians σ² = Σ (X−μ)²·P(X)
B16 = =E13 [cache: 0.5]
~~~

## Butir 12

~~~text
Baris 17
A17 = Deviasi standar σ = √σ²
B17 = =SQRT(B15) [cache: 0]
~~~

## Butir 13

~~~text
Baris 19
A19 = Perhitungan dengan Fungsi Excel
~~~

## Butir 14

~~~text
Baris 20
A20 = σ² = E(X²) − [E(X)]²  dengan  E(X²) = Σ X²·P(X)
~~~

## Butir 15

~~~text
Baris 21
A21 = E(X²) = Σ X²·P(X)
B21 = =SUMPRODUCT(A10:A12^2,B10:B12) [cache: 1.5]
~~~

## Butir 16

~~~text
Baris 22
A22 = Varians σ² = E(X²) − μ²
B22 = =B20-B6^2 [cache: -1]
~~~

## Butir 17

~~~text
Baris 23
A23 = Deviasi standar σ = √σ²
B23 = =SQRT(B21) [cache: 1.224744871391589]
~~~

## Butir 18

~~~text
Baris 25
A25 = Kesimpulan
~~~

## Butir 19

~~~text
Baris 26
A26 = Varians = 0,5 dan deviasi standar ≈ 0,7071. Artinya jumlah sisi Muka rata-rata menyimpang sekitar 0,71 dari rata-ratanya (1).
~~~

## Butir 20

~~~text
Gambar 1, jangkar baris 2 kolom 1 — lembar-02-gambar-01.png
~~~
