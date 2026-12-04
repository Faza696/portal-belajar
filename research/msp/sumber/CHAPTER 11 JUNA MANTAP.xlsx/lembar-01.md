# CHAPTER 11 JUNA MANTAP.xlsx — lembar 1 (Lembar1)

Visibilitas visible. Rentang gabungan K1:O3. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
K1 = Uji Levene (Uji asumsi Kehomogenan Varians)
~~~

## Butir 02

~~~text
Baris 2
A2 = Data
B2 = Club 1
C2 = Club 2
D2 = Club 3
F2 = SST
G2 = Club 1
H2 = Club 2
I2 = Club 3
~~~

## Butir 03

~~~text
Baris 3
B3 = 254
C3 = 234
D3 = 200
G3 = =(B3-$C$10)^2 [cache: 729]
H3 = =(C3-$C$10)^2 [cache: 49]
I3 = =(D3-$C$10)^2 [cache: 729]
~~~

## Butir 04

~~~text
Baris 4
B4 = 263
C4 = 218
D4 = 222
G4 = =(B4-$C$10)^2 [cache: 1296]
H4 = =(C4-$C$10)^2 [cache: 81]
I4 = =(D4-$C$10)^2 [cache: 25]
K4 = Club 1
L4 = Club 2
M4 = Club 3
O4 = Selisih Absolut tiap kelompok
~~~

## Butir 05

~~~text
Baris 5
B5 = 241
C5 = 235
D5 = 197
G5 = =(B5-$C$10)^2 [cache: 196]
H5 = =(C5-$C$10)^2 [cache: 64]
I5 = =(D5-$C$10)^2 [cache: 900]
K5 = 254
L5 = 234
M5 = 200
P5 = Club 1
Q5 = Club 2
R5 = Club 3
~~~

## Butir 06

~~~text
Baris 6
B6 = 237
C6 = 227
D6 = 206
G6 = =(B6-$C$10)^2 [cache: 100]
H6 = =(C6-$C$10)^2 [cache: 0]
I6 = =(D6-$C$10)^2 [cache: 441]
K6 = 263
L6 = 218
M6 = 222
P6 = =ABS(K5-K$12) [cache: 3]
Q6 = =ABS(L5-L$12) [cache: 7]
R6 = =ABS(M5-M$12) [cache: 4]
~~~

## Butir 07

~~~text
Baris 7
B7 = 251
C7 = 216
D7 = 204
G7 = =(B7-$C$10)^2 [cache: 576]
H7 = =(C7-$C$10)^2 [cache: 121]
I7 = =(D7-$C$10)^2 [cache: 529]
K7 = 241
L7 = 235
M7 = 197
P7 = =ABS(K6-K$12) [cache: 12]
Q7 = =ABS(L6-L$12) [cache: 9]
R7 = =ABS(M6-M$12) [cache: 18]
~~~

## Butir 08

~~~text
Baris 8
A8 = Jumlah
B8 = =SUM(B3:B7) [cache: 1246]
C8 = =SUM(C3:C7) [cache: 1130]
D8 = =SUM(D3:D7) [cache: 1029]
F8 = =SUM(G3:I7) [cache: 5836]
K8 = 237
L8 = 227
M8 = 206
P8 = =ABS(K7-K$12) [cache: 10]
Q8 = =ABS(L7-L$12) [cache: 8]
R8 = =ABS(M7-M$12) [cache: 7]
~~~

## Butir 09

~~~text
Baris 9
A9 = Rata-rata (X bar j)
B9 = =AVERAGE(B3:B7) [cache: 249.2]
C9 = =AVERAGE(C3:C7) [cache: 226]
D9 = =AVERAGE(D3:D7) [cache: 205.8]
K9 = 251
L9 = 216
M9 = 204
P9 = =ABS(K8-K$12) [cache: 14]
Q9 = =ABS(L8-L$12) [cache: 0]
R9 = =ABS(M8-M$12) [cache: 2]
~~~

## Butir 10

~~~text
Baris 10
B10 = Xbar (bar)
C10 = =AVERAGE(B9:D9) [cache: 227]
J10 = Jumlah
K10 = =SUM(K5:K9) [cache: 1246]
L10 = =SUM(L5:L9) [cache: 1130]
M10 = =SUM(M5:M9) [cache: 1029]
P10 = =ABS(K9-K$12) [cache: 0]
Q10 = =ABS(L9-L$12) [cache: 11]
R10 = =ABS(M9-M$12) [cache: 0]
~~~

## Butir 11

~~~text
Baris 11
J11 = Rata-rata
K11 = =AVERAGE(K5:K9) [cache: 249.2]
L11 = =AVERAGE(L5:L9) [cache: 226]
M11 = =AVERAGE(M5:M9) [cache: 205.8]
O11 = Rata-rata
P11 = =AVERAGE(P6:P10) [cache: 7.8]
Q11 = =AVERAGE(Q6:Q10) [cache: 7]
R11 = =AVERAGE(R6:R10) [cache: 6.2]
~~~

## Butir 12

~~~text
Baris 12
A12 = SSA
B12 = Club 1
C12 = Club 2
D12 = Club 3
J12 = Median
K12 = =MEDIAN(K5:K9) [cache: 251]
L12 = =MEDIAN(L5:L9) [cache: 227]
M12 = =MEDIAN(M5:M9) [cache: 204]
~~~

## Butir 13

~~~text
Baris 13
A13 = =SUM(B13:D13) [cache: 4716.399999999995]
B13 = =5*(B9-$C$10)^2 [cache: 2464.1999999999975]
C13 = =5*(C9-$C$10)^2 [cache: 5]
D13 = =5*(D9-$C$10)^2 [cache: 2247.1999999999975]
~~~

## Butir 14

~~~text
Baris 14
J14 = grand mean dari selisih absolut
M14 = =AVERAGE(P11:R11) [cache: 7]
~~~

## Butir 15

~~~text
Baris 15
A15 = SSW
B15 = Club 1
C15 = Club 2
D15 = Club 3
~~~

## Butir 16

~~~text
Baris 16
B16 = =(B3-B$9)^2 [cache: 23.04000000000011]
C16 = =(C3-C$9)^2 [cache: 64]
D16 = =(D3-D$9)^2 [cache: 33.64000000000013]
J16 = SSA* (SSTA untuk uji levene)
~~~

## Butir 17

~~~text
Baris 17
B17 = =(B4-B$9)^2 [cache: 190.4400000000003]
C17 = =(C4-C$9)^2 [cache: 64]
D17 = =(D4-D$9)^2 [cache: 262.43999999999966]
K17 = Club 1
L17 = Club 2
M17 = Club 3
~~~

## Butir 18

~~~text
Baris 18
B18 = =(B5-B$9)^2 [cache: 67.23999999999981]
C18 = =(C5-C$9)^2 [cache: 81]
D18 = =(D5-D$9)^2 [cache: 77.4400000000002]
J18 = =SUM(K18:M18) [cache: 6.399999999999997]
K18 = =5*(P11-$M$14)^2 [cache: 3.1999999999999984]
L18 = =5*(Q11-$M$14)^2 [cache: 0]
M18 = =5*(R11-$M$14)^2 [cache: 3.1999999999999984]
~~~

## Butir 19

~~~text
Baris 19
B19 = =(B6-B$9)^2 [cache: 148.83999999999972]
C19 = =(C6-C$9)^2 [cache: 1]
D19 = =(D6-D$9)^2 [cache: 0.039999999999995456]
~~~

## Butir 20

~~~text
Baris 20
B20 = =(B7-B$9)^2 [cache: 3.240000000000041]
C20 = =(C7-C$9)^2 [cache: 100]
D20 = =(D7-D$9)^2 [cache: 3.240000000000041]
J20 = SSW*
~~~

## Butir 21

~~~text
Baris 21
A21 = =SUM(B16:D20) [cache: 1119.5999999999997]
K21 = Club 1
L21 = Club 2
M21 = Club 3
~~~

## Butir 22

~~~text
Baris 22
K22 = =(P6-P$11)^2 [cache: 23.04]
L22 = =(Q6-Q$11)^2 [cache: 0]
M22 = =(R6-R$11)^2 [cache: 4.840000000000001]
~~~

## Butir 23

~~~text
Baris 23
A23 = Analysis of Variance
K23 = =(P7-P$11)^2 [cache: 17.64]
L23 = =(Q7-Q$11)^2 [cache: 4]
M23 = =(R7-R$11)^2 [cache: 139.24]
~~~

## Butir 24

~~~text
Baris 24
K24 = =(P8-P$11)^2 [cache: 4.840000000000001]
L24 = =(Q8-Q$11)^2 [cache: 1]
M24 = =(R8-R$11)^2 [cache: 0.6399999999999997]
~~~

## Butir 25

~~~text
Baris 25
A25 = SV
B25 = df
C25 = SS
D25 = MS
E25 = Fhitung
F25 = |
K25 = =(P9-P$11)^2 [cache: 38.440000000000005]
L25 = =(Q9-Q$11)^2 [cache: 49]
M25 = =(R9-R$11)^2 [cache: 17.64]
~~~

## Butir 26

~~~text
Baris 26
A26 = Among groups
B26 = =3-1 [cache: 2]
C26 = =A13 [cache: 4716.399999999995]
D26 = =C26/B26 [cache: 2358.1999999999975]
E26 = =D26/D27 [cache: 25.275455519828494]
K26 = =(P10-P$11)^2 [cache: 60.839999999999996]
L26 = =(Q10-Q$11)^2 [cache: 16]
M26 = =(R10-R$11)^2 [cache: 38.440000000000005]
~~~

## Butir 27

~~~text
Baris 27
A27 = within group
B27 = =15-3 [cache: 12]
C27 = =A21 [cache: 1119.5999999999997]
D27 = =C27/B27 [cache: 93.29999999999997]
J27 = =SUM(K22:M26) [cache: 415.5999999999999]
~~~

## Butir 28

~~~text
Baris 28
A28 = total
B28 = =15-1 [cache: 14]
C28 = =C26+C27 [cache: 5835.9999999999945]
~~~

## Butir 29

~~~text
Baris 29
B29 = Bukti SST
C29 = =C28 [cache: 5835.9999999999945]
J29 = H₁ (Hipotesis Alternatif):
~~~

## Butir 30

~~~text
Baris 30
J30 = Tidak semua varians kelompok sama.
~~~

## Butir 31

~~~text
Baris 31
A31 = F(0,05;2;12)
B31 = 3.88
J31 = Minimal ada satu kelompok yang memiliki varians berbeda.
~~~

## Butir 32

~~~text
Baris 32
A32 = F(0,01;2;12)
B32 = 8.93
~~~

## Butir 33

~~~text
Baris 33
J33 = Analisis of Varians untuk uji Levene
~~~

## Butir 34

~~~text
Baris 34
A34 = Hipotesis
J34 = SV
K34 = df
L34 = SS
M34 = MS
N34 = Fhitung
O34 = F(0.05;2;12)
~~~

## Butir 35

~~~text
Baris 35
J35 = A*
K35 = =3-1 [cache: 2]
L35 = =J18 [cache: 6.399999999999997]
M35 = =L35/K35 [cache: 3.1999999999999984]
N35 = =M35/M36 [cache: 0.09239653512993261]
O35 = 3.88
~~~

## Butir 36

~~~text
Baris 36
J36 = W*
K36 = =15-3 [cache: 12]
L36 = =J27 [cache: 415.5999999999999]
M36 = =L36/K36 [cache: 34.633333333333326]
~~~

## Butir 37

~~~text
Baris 37
J37 = T*
K37 = =15-1 [cache: 14]
L37 = =L35+L36 [cache: 421.9999999999999]
~~~

## Butir 38

~~~text
Baris 39
A39 = Kesimpulan
B39 = Karena Fhitung > Ftabel, maka tolak Ho
J39 = Kesimpulan
~~~

## Butir 39

~~~text
Baris 40
B40 = Setidaknya ada 1 jenis stik golf yang menghasilkan jark pukulan yang berbeda
J40 = Karena F Hitung < F Tabel, maka tidak punya cukup bukti untuk tolak H0 sehingga Varians semua kelompok adalah sama.
~~~

## Butir 40

~~~text
Baris 42
A42 = Prosedur Tukey Cramer
~~~

## Butir 41

~~~text
Baris 47
A47 = Qu (nilai Tukey dengan db (c; n-c)
~~~

## Butir 42

~~~text
Baris 49
A49 = Qu (alpha; c; n-c) =
B49 = Qu (0.05;3;112)
C49 = 3.77
~~~

## Butir 43

~~~text
Baris 50
B50 = Qu (0.05;3;112)
C50 = 5.05
~~~

## Butir 44

~~~text
Baris 52
A52 = MSW
B52 = 93.3
~~~

## Butir 45

~~~text
Baris 54
A54 = Critrical Range (5%)
B54 = =C49*(SQRT((B52/2)*(1/5+1/5))) [cache: 16.285352744107204]
~~~

## Butir 46

~~~text
Baris 55
A55 = Critica Range (1%)
B55 = =C50*(SQRT((B52/2)*(1/5+1/5))) [cache: 21.814597177119726]
~~~

## Butir 47

~~~text
Baris 57
A57 = Selisih rata-rata
B57 = c1-c2
C57 = =ABS(B9-C9) [cache: 23.19999999999999]
~~~

## Butir 48

~~~text
Baris 58
B58 = c1-c3
C58 = =ABS(B9-D9) [cache: 43.39999999999998]
~~~

## Butir 49

~~~text
Baris 59
B59 = c2-c3
C59 = =ABS(C9-D9) [cache: 20.19999999999999]
~~~

## Butir 50

~~~text
Gambar 1, jangkar baris 35 kolom 1 — lembar-01-gambar-01.jpeg
~~~

## Butir 51

~~~text
Gambar 2, jangkar baris 42 kolom 1 — lembar-01-gambar-02.jpeg
~~~

## Butir 52

~~~text
Gambar 3, jangkar baris 16 kolom 14 — lembar-01-gambar-03.jpeg
~~~

## Butir 53

~~~text
Gambar 4, jangkar baris 21 kolom 14 — lembar-01-gambar-04.jpeg
~~~
