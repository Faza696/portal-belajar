# Praktikum 2_Chapter 4_MSP.xlsx — lembar 1 (Chapter 4)

Visibilitas visible. Rentang gabungan nihil. Cache rumus mengikuti nilai yang tersimpan di sumber.

## Butir 01

~~~text
Baris 1
A1 = CHAPTER 4 — BASIC PROBABILITY
~~~

## Butir 02

~~~text
Baris 3
A3 = DATA SIMULASI (RANDBETWEEN & RAND) — 100 percobaan
~~~

## Butir 03

~~~text
Baris 4
A4 = Simulasi A: pilih 1 dari 439 mahasiswa
E4 = Simulasi B: 100 sumur minyak
~~~

## Butir 04

~~~text
Baris 5
A5 = Percobaan
B5 = Nomor acak  RANDBETWEEN
C5 = Kategori
E5 = u1  RAND()
F5 = Hasil sumur
G5 = u2  RAND()
H5 = Dites?
~~~

## Butir 05

~~~text
Baris 6
A6 = 1
B6 = =RANDBETWEEN(1,439) [cache: 192]
C6 = =IF(B6<=$B$164,$A$164,IF(B6<=$B$165,$A$165,IF(B6<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E6 = =RAND() [cache: 0.7750933902877153]
F6 = =IF(E6<$B$150,"S","U") [cache: 'U']
G6 = =RAND() [cache: 0.9434921331963522]
H6 = =IF(G6<IF(F6="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 06

~~~text
Baris 7
A7 = 2
B7 = =RANDBETWEEN(1,439) [cache: 241]
C7 = =IF(B7<=$B$164,$A$164,IF(B7<=$B$165,$A$165,IF(B7<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E7 = =RAND() [cache: 0.37143994221649446]
F7 = =IF(E7<$B$150,"S","U") [cache: 'S']
G7 = =RAND() [cache: 0.4989583409532745]
H7 = =IF(G7<IF(F7="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 07

~~~text
Baris 8
A8 = 3
B8 = =RANDBETWEEN(1,439) [cache: 70]
C8 = =IF(B8<=$B$164,$A$164,IF(B8<=$B$165,$A$165,IF(B8<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E8 = =RAND() [cache: 0.39139035384823717]
F8 = =IF(E8<$B$150,"S","U") [cache: 'S']
G8 = =RAND() [cache: 0.8483093366690483]
H8 = =IF(G8<IF(F8="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 08

~~~text
Baris 9
A9 = 4
B9 = =RANDBETWEEN(1,439) [cache: 309]
C9 = =IF(B9<=$B$164,$A$164,IF(B9<=$B$165,$A$165,IF(B9<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E9 = =RAND() [cache: 0.3717218468418598]
F9 = =IF(E9<$B$150,"S","U") [cache: 'S']
G9 = =RAND() [cache: 0.6066052605649802]
H9 = =IF(G9<IF(F9="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 09

~~~text
Baris 10
A10 = 5
B10 = =RANDBETWEEN(1,439) [cache: 37]
C10 = =IF(B10<=$B$164,$A$164,IF(B10<=$B$165,$A$165,IF(B10<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E10 = =RAND() [cache: 0.16059709649142373]
F10 = =IF(E10<$B$150,"S","U") [cache: 'S']
G10 = =RAND() [cache: 0.3353722813591098]
H10 = =IF(G10<IF(F10="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 10

~~~text
Baris 11
A11 = 6
B11 = =RANDBETWEEN(1,439) [cache: 355]
C11 = =IF(B11<=$B$164,$A$164,IF(B11<=$B$165,$A$165,IF(B11<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E11 = =RAND() [cache: 0.9508381786734534]
F11 = =IF(E11<$B$150,"S","U") [cache: 'U']
G11 = =RAND() [cache: 0.3359601726726932]
H11 = =IF(G11<IF(F11="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 11

~~~text
Baris 12
A12 = 7
B12 = =RANDBETWEEN(1,439) [cache: 295]
C12 = =IF(B12<=$B$164,$A$164,IF(B12<=$B$165,$A$165,IF(B12<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E12 = =RAND() [cache: 0.28093760827103176]
F12 = =IF(E12<$B$150,"S","U") [cache: 'S']
G12 = =RAND() [cache: 0.6869974813638062]
H12 = =IF(G12<IF(F12="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 12

~~~text
Baris 13
A13 = 8
B13 = =RANDBETWEEN(1,439) [cache: 248]
C13 = =IF(B13<=$B$164,$A$164,IF(B13<=$B$165,$A$165,IF(B13<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E13 = =RAND() [cache: 0.9689560078621564]
F13 = =IF(E13<$B$150,"S","U") [cache: 'U']
G13 = =RAND() [cache: 0.48772406845606453]
H13 = =IF(G13<IF(F13="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 13

~~~text
Baris 14
A14 = 9
B14 = =RANDBETWEEN(1,439) [cache: 43]
C14 = =IF(B14<=$B$164,$A$164,IF(B14<=$B$165,$A$165,IF(B14<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E14 = =RAND() [cache: 0.8920661851774841]
F14 = =IF(E14<$B$150,"S","U") [cache: 'U']
G14 = =RAND() [cache: 0.7116468402644537]
H14 = =IF(G14<IF(F14="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 14

~~~text
Baris 15
A15 = 10
B15 = =RANDBETWEEN(1,439) [cache: 18]
C15 = =IF(B15<=$B$164,$A$164,IF(B15<=$B$165,$A$165,IF(B15<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E15 = =RAND() [cache: 0.8926768200973748]
F15 = =IF(E15<$B$150,"S","U") [cache: 'U']
G15 = =RAND() [cache: 0.7315676419925059]
H15 = =IF(G15<IF(F15="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 15

~~~text
Baris 16
A16 = 11
B16 = =RANDBETWEEN(1,439) [cache: 110]
C16 = =IF(B16<=$B$164,$A$164,IF(B16<=$B$165,$A$165,IF(B16<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E16 = =RAND() [cache: 0.8171085159020961]
F16 = =IF(E16<$B$150,"S","U") [cache: 'U']
G16 = =RAND() [cache: 0.11287034913067018]
H16 = =IF(G16<IF(F16="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 16

~~~text
Baris 17
A17 = 12
B17 = =RANDBETWEEN(1,439) [cache: 306]
C17 = =IF(B17<=$B$164,$A$164,IF(B17<=$B$165,$A$165,IF(B17<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E17 = =RAND() [cache: 0.0009043857197543748]
F17 = =IF(E17<$B$150,"S","U") [cache: 'S']
G17 = =RAND() [cache: 0.2440754613498335]
H17 = =IF(G17<IF(F17="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 17

~~~text
Baris 18
A18 = 13
B18 = =RANDBETWEEN(1,439) [cache: 138]
C18 = =IF(B18<=$B$164,$A$164,IF(B18<=$B$165,$A$165,IF(B18<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E18 = =RAND() [cache: 0.39087864882466916]
F18 = =IF(E18<$B$150,"S","U") [cache: 'S']
G18 = =RAND() [cache: 0.40865837170673236]
H18 = =IF(G18<IF(F18="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 18

~~~text
Baris 19
A19 = 14
B19 = =RANDBETWEEN(1,439) [cache: 422]
C19 = =IF(B19<=$B$164,$A$164,IF(B19<=$B$165,$A$165,IF(B19<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E19 = =RAND() [cache: 0.007555900097024892]
F19 = =IF(E19<$B$150,"S","U") [cache: 'S']
G19 = =RAND() [cache: 0.4808188382153785]
H19 = =IF(G19<IF(F19="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 19

~~~text
Baris 20
A20 = 15
B20 = =RANDBETWEEN(1,439) [cache: 250]
C20 = =IF(B20<=$B$164,$A$164,IF(B20<=$B$165,$A$165,IF(B20<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E20 = =RAND() [cache: 0.7086483991566777]
F20 = =IF(E20<$B$150,"S","U") [cache: 'U']
G20 = =RAND() [cache: 0.12232490388330575]
H20 = =IF(G20<IF(F20="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 20

~~~text
Baris 21
A21 = 16
B21 = =RANDBETWEEN(1,439) [cache: 143]
C21 = =IF(B21<=$B$164,$A$164,IF(B21<=$B$165,$A$165,IF(B21<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E21 = =RAND() [cache: 0.7204998519349994]
F21 = =IF(E21<$B$150,"S","U") [cache: 'U']
G21 = =RAND() [cache: 0.9913331438617418]
H21 = =IF(G21<IF(F21="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 21

~~~text
Baris 22
A22 = 17
B22 = =RANDBETWEEN(1,439) [cache: 31]
C22 = =IF(B22<=$B$164,$A$164,IF(B22<=$B$165,$A$165,IF(B22<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E22 = =RAND() [cache: 0.5459037554624533]
F22 = =IF(E22<$B$150,"S","U") [cache: 'U']
G22 = =RAND() [cache: 0.12466330603225295]
H22 = =IF(G22<IF(F22="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 22

~~~text
Baris 23
A23 = 18
B23 = =RANDBETWEEN(1,439) [cache: 149]
C23 = =IF(B23<=$B$164,$A$164,IF(B23<=$B$165,$A$165,IF(B23<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E23 = =RAND() [cache: 0.1918633367064554]
F23 = =IF(E23<$B$150,"S","U") [cache: 'S']
G23 = =RAND() [cache: 0.041683615719471434]
H23 = =IF(G23<IF(F23="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 23

~~~text
Baris 24
A24 = 19
B24 = =RANDBETWEEN(1,439) [cache: 117]
C24 = =IF(B24<=$B$164,$A$164,IF(B24<=$B$165,$A$165,IF(B24<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E24 = =RAND() [cache: 0.1586319998306438]
F24 = =IF(E24<$B$150,"S","U") [cache: 'S']
G24 = =RAND() [cache: 0.7245233366069271]
H24 = =IF(G24<IF(F24="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 24

~~~text
Baris 25
A25 = 20
B25 = =RANDBETWEEN(1,439) [cache: 203]
C25 = =IF(B25<=$B$164,$A$164,IF(B25<=$B$165,$A$165,IF(B25<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E25 = =RAND() [cache: 0.4301830570631988]
F25 = =IF(E25<$B$150,"S","U") [cache: 'U']
G25 = =RAND() [cache: 0.5918713219697816]
H25 = =IF(G25<IF(F25="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 25

~~~text
Baris 26
A26 = 21
B26 = =RANDBETWEEN(1,439) [cache: 439]
C26 = =IF(B26<=$B$164,$A$164,IF(B26<=$B$165,$A$165,IF(B26<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E26 = =RAND() [cache: 0.9779710162813896]
F26 = =IF(E26<$B$150,"S","U") [cache: 'U']
G26 = =RAND() [cache: 0.14717197328839537]
H26 = =IF(G26<IF(F26="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 26

~~~text
Baris 27
A27 = 22
B27 = =RANDBETWEEN(1,439) [cache: 315]
C27 = =IF(B27<=$B$164,$A$164,IF(B27<=$B$165,$A$165,IF(B27<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E27 = =RAND() [cache: 0.6181566720638332]
F27 = =IF(E27<$B$150,"S","U") [cache: 'U']
G27 = =RAND() [cache: 0.868297892120369]
H27 = =IF(G27<IF(F27="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 27

~~~text
Baris 28
A28 = 23
B28 = =RANDBETWEEN(1,439) [cache: 220]
C28 = =IF(B28<=$B$164,$A$164,IF(B28<=$B$165,$A$165,IF(B28<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E28 = =RAND() [cache: 0.44077691243222183]
F28 = =IF(E28<$B$150,"S","U") [cache: 'U']
G28 = =RAND() [cache: 0.6907398340681071]
H28 = =IF(G28<IF(F28="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 28

~~~text
Baris 29
A29 = 24
B29 = =RANDBETWEEN(1,439) [cache: 4]
C29 = =IF(B29<=$B$164,$A$164,IF(B29<=$B$165,$A$165,IF(B29<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E29 = =RAND() [cache: 0.2802478203518727]
F29 = =IF(E29<$B$150,"S","U") [cache: 'S']
G29 = =RAND() [cache: 0.6459896974889318]
H29 = =IF(G29<IF(F29="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 29

~~~text
Baris 30
A30 = 25
B30 = =RANDBETWEEN(1,439) [cache: 411]
C30 = =IF(B30<=$B$164,$A$164,IF(B30<=$B$165,$A$165,IF(B30<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E30 = =RAND() [cache: 0.7005543468261596]
F30 = =IF(E30<$B$150,"S","U") [cache: 'U']
G30 = =RAND() [cache: 0.3628047215321518]
H30 = =IF(G30<IF(F30="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 30

~~~text
Baris 31
A31 = 26
B31 = =RANDBETWEEN(1,439) [cache: 195]
C31 = =IF(B31<=$B$164,$A$164,IF(B31<=$B$165,$A$165,IF(B31<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E31 = =RAND() [cache: 0.2143652073829191]
F31 = =IF(E31<$B$150,"S","U") [cache: 'S']
G31 = =RAND() [cache: 0.5235553246213093]
H31 = =IF(G31<IF(F31="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 31

~~~text
Baris 32
A32 = 27
B32 = =RANDBETWEEN(1,439) [cache: 118]
C32 = =IF(B32<=$B$164,$A$164,IF(B32<=$B$165,$A$165,IF(B32<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E32 = =RAND() [cache: 0.82534566219099]
F32 = =IF(E32<$B$150,"S","U") [cache: 'U']
G32 = =RAND() [cache: 0.30624434755292784]
H32 = =IF(G32<IF(F32="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 32

~~~text
Baris 33
A33 = 28
B33 = =RANDBETWEEN(1,439) [cache: 2]
C33 = =IF(B33<=$B$164,$A$164,IF(B33<=$B$165,$A$165,IF(B33<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E33 = =RAND() [cache: 0.3761820497112853]
F33 = =IF(E33<$B$150,"S","U") [cache: 'S']
G33 = =RAND() [cache: 0.9733033385129679]
H33 = =IF(G33<IF(F33="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 33

~~~text
Baris 34
A34 = 29
B34 = =RANDBETWEEN(1,439) [cache: 187]
C34 = =IF(B34<=$B$164,$A$164,IF(B34<=$B$165,$A$165,IF(B34<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E34 = =RAND() [cache: 0.1709110566520875]
F34 = =IF(E34<$B$150,"S","U") [cache: 'S']
G34 = =RAND() [cache: 0.04355122456247362]
H34 = =IF(G34<IF(F34="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 34

~~~text
Baris 35
A35 = 30
B35 = =RANDBETWEEN(1,439) [cache: 216]
C35 = =IF(B35<=$B$164,$A$164,IF(B35<=$B$165,$A$165,IF(B35<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E35 = =RAND() [cache: 0.08114355660236006]
F35 = =IF(E35<$B$150,"S","U") [cache: 'S']
G35 = =RAND() [cache: 0.3857008702122552]
H35 = =IF(G35<IF(F35="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 35

~~~text
Baris 36
A36 = 31
B36 = =RANDBETWEEN(1,439) [cache: 308]
C36 = =IF(B36<=$B$164,$A$164,IF(B36<=$B$165,$A$165,IF(B36<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E36 = =RAND() [cache: 0.2608475693459731]
F36 = =IF(E36<$B$150,"S","U") [cache: 'S']
G36 = =RAND() [cache: 0.9576170692502245]
H36 = =IF(G36<IF(F36="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 36

~~~text
Baris 37
A37 = 32
B37 = =RANDBETWEEN(1,439) [cache: 118]
C37 = =IF(B37<=$B$164,$A$164,IF(B37<=$B$165,$A$165,IF(B37<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E37 = =RAND() [cache: 0.21276381427017343]
F37 = =IF(E37<$B$150,"S","U") [cache: 'S']
G37 = =RAND() [cache: 0.7305880243605007]
H37 = =IF(G37<IF(F37="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 37

~~~text
Baris 38
A38 = 33
B38 = =RANDBETWEEN(1,439) [cache: 244]
C38 = =IF(B38<=$B$164,$A$164,IF(B38<=$B$165,$A$165,IF(B38<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E38 = =RAND() [cache: 0.33046266917177647]
F38 = =IF(E38<$B$150,"S","U") [cache: 'S']
G38 = =RAND() [cache: 0.3100380683015307]
H38 = =IF(G38<IF(F38="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 38

~~~text
Baris 39
A39 = 34
B39 = =RANDBETWEEN(1,439) [cache: 393]
C39 = =IF(B39<=$B$164,$A$164,IF(B39<=$B$165,$A$165,IF(B39<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E39 = =RAND() [cache: 0.47138262965182554]
F39 = =IF(E39<$B$150,"S","U") [cache: 'U']
G39 = =RAND() [cache: 0.5643978720283142]
H39 = =IF(G39<IF(F39="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 39

~~~text
Baris 40
A40 = 35
B40 = =RANDBETWEEN(1,439) [cache: 60]
C40 = =IF(B40<=$B$164,$A$164,IF(B40<=$B$165,$A$165,IF(B40<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E40 = =RAND() [cache: 0.9179186983832976]
F40 = =IF(E40<$B$150,"S","U") [cache: 'U']
G40 = =RAND() [cache: 0.7893892235823674]
H40 = =IF(G40<IF(F40="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 40

~~~text
Baris 41
A41 = 36
B41 = =RANDBETWEEN(1,439) [cache: 352]
C41 = =IF(B41<=$B$164,$A$164,IF(B41<=$B$165,$A$165,IF(B41<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E41 = =RAND() [cache: 0.8746600058774879]
F41 = =IF(E41<$B$150,"S","U") [cache: 'U']
G41 = =RAND() [cache: 0.7897972953178356]
H41 = =IF(G41<IF(F41="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 41

~~~text
Baris 42
A42 = 37
B42 = =RANDBETWEEN(1,439) [cache: 197]
C42 = =IF(B42<=$B$164,$A$164,IF(B42<=$B$165,$A$165,IF(B42<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E42 = =RAND() [cache: 0.3010096202596524]
F42 = =IF(E42<$B$150,"S","U") [cache: 'S']
G42 = =RAND() [cache: 0.1925914779857486]
H42 = =IF(G42<IF(F42="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 42

~~~text
Baris 43
A43 = 38
B43 = =RANDBETWEEN(1,439) [cache: 18]
C43 = =IF(B43<=$B$164,$A$164,IF(B43<=$B$165,$A$165,IF(B43<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E43 = =RAND() [cache: 0.7160514042860889]
F43 = =IF(E43<$B$150,"S","U") [cache: 'U']
G43 = =RAND() [cache: 0.17350177998433436]
H43 = =IF(G43<IF(F43="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 43

~~~text
Baris 44
A44 = 39
B44 = =RANDBETWEEN(1,439) [cache: 182]
C44 = =IF(B44<=$B$164,$A$164,IF(B44<=$B$165,$A$165,IF(B44<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E44 = =RAND() [cache: 0.3286498531518871]
F44 = =IF(E44<$B$150,"S","U") [cache: 'S']
G44 = =RAND() [cache: 0.8220821622770419]
H44 = =IF(G44<IF(F44="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 44

~~~text
Baris 45
A45 = 40
B45 = =RANDBETWEEN(1,439) [cache: 369]
C45 = =IF(B45<=$B$164,$A$164,IF(B45<=$B$165,$A$165,IF(B45<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E45 = =RAND() [cache: 0.9863176285787824]
F45 = =IF(E45<$B$150,"S","U") [cache: 'U']
G45 = =RAND() [cache: 0.9492471968319326]
H45 = =IF(G45<IF(F45="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 45

~~~text
Baris 46
A46 = 41
B46 = =RANDBETWEEN(1,439) [cache: 190]
C46 = =IF(B46<=$B$164,$A$164,IF(B46<=$B$165,$A$165,IF(B46<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E46 = =RAND() [cache: 0.8117017888479725]
F46 = =IF(E46<$B$150,"S","U") [cache: 'U']
G46 = =RAND() [cache: 0.4557553539735065]
H46 = =IF(G46<IF(F46="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 46

~~~text
Baris 47
A47 = 42
B47 = =RANDBETWEEN(1,439) [cache: 246]
C47 = =IF(B47<=$B$164,$A$164,IF(B47<=$B$165,$A$165,IF(B47<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E47 = =RAND() [cache: 0.86569351619212]
F47 = =IF(E47<$B$150,"S","U") [cache: 'U']
G47 = =RAND() [cache: 0.2719585033953438]
H47 = =IF(G47<IF(F47="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 47

~~~text
Baris 48
A48 = 43
B48 = =RANDBETWEEN(1,439) [cache: 391]
C48 = =IF(B48<=$B$164,$A$164,IF(B48<=$B$165,$A$165,IF(B48<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E48 = =RAND() [cache: 0.22315197944212717]
F48 = =IF(E48<$B$150,"S","U") [cache: 'S']
G48 = =RAND() [cache: 0.11250764505302646]
H48 = =IF(G48<IF(F48="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 48

~~~text
Baris 49
A49 = 44
B49 = =RANDBETWEEN(1,439) [cache: 429]
C49 = =IF(B49<=$B$164,$A$164,IF(B49<=$B$165,$A$165,IF(B49<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E49 = =RAND() [cache: 0.8839974536339569]
F49 = =IF(E49<$B$150,"S","U") [cache: 'U']
G49 = =RAND() [cache: 0.20431401399820426]
H49 = =IF(G49<IF(F49="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 49

~~~text
Baris 50
A50 = 45
B50 = =RANDBETWEEN(1,439) [cache: 396]
C50 = =IF(B50<=$B$164,$A$164,IF(B50<=$B$165,$A$165,IF(B50<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E50 = =RAND() [cache: 0.1657516839336859]
F50 = =IF(E50<$B$150,"S","U") [cache: 'S']
G50 = =RAND() [cache: 0.28270560331377215]
H50 = =IF(G50<IF(F50="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 50

~~~text
Baris 51
A51 = 46
B51 = =RANDBETWEEN(1,439) [cache: 280]
C51 = =IF(B51<=$B$164,$A$164,IF(B51<=$B$165,$A$165,IF(B51<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E51 = =RAND() [cache: 0.253375858591148]
F51 = =IF(E51<$B$150,"S","U") [cache: 'S']
G51 = =RAND() [cache: 0.4263865819218604]
H51 = =IF(G51<IF(F51="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 51

~~~text
Baris 52
A52 = 47
B52 = =RANDBETWEEN(1,439) [cache: 54]
C52 = =IF(B52<=$B$164,$A$164,IF(B52<=$B$165,$A$165,IF(B52<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E52 = =RAND() [cache: 0.914828483600052]
F52 = =IF(E52<$B$150,"S","U") [cache: 'U']
G52 = =RAND() [cache: 0.13027230600686968]
H52 = =IF(G52<IF(F52="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 52

~~~text
Baris 53
A53 = 48
B53 = =RANDBETWEEN(1,439) [cache: 208]
C53 = =IF(B53<=$B$164,$A$164,IF(B53<=$B$165,$A$165,IF(B53<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E53 = =RAND() [cache: 0.21855110655193588]
F53 = =IF(E53<$B$150,"S","U") [cache: 'S']
G53 = =RAND() [cache: 0.6795237032021788]
H53 = =IF(G53<IF(F53="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 53

~~~text
Baris 54
A54 = 49
B54 = =RANDBETWEEN(1,439) [cache: 105]
C54 = =IF(B54<=$B$164,$A$164,IF(B54<=$B$165,$A$165,IF(B54<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E54 = =RAND() [cache: 0.6033936733218217]
F54 = =IF(E54<$B$150,"S","U") [cache: 'U']
G54 = =RAND() [cache: 0.6280682520474563]
H54 = =IF(G54<IF(F54="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 54

~~~text
Baris 55
A55 = 50
B55 = =RANDBETWEEN(1,439) [cache: 198]
C55 = =IF(B55<=$B$164,$A$164,IF(B55<=$B$165,$A$165,IF(B55<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E55 = =RAND() [cache: 0.4972813183628546]
F55 = =IF(E55<$B$150,"S","U") [cache: 'U']
G55 = =RAND() [cache: 0.9647059313484951]
H55 = =IF(G55<IF(F55="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 55

~~~text
Baris 56
A56 = 51
B56 = =RANDBETWEEN(1,439) [cache: 280]
C56 = =IF(B56<=$B$164,$A$164,IF(B56<=$B$165,$A$165,IF(B56<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E56 = =RAND() [cache: 0.5621980861891686]
F56 = =IF(E56<$B$150,"S","U") [cache: 'U']
G56 = =RAND() [cache: 0.8936231668174246]
H56 = =IF(G56<IF(F56="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 56

~~~text
Baris 57
A57 = 52
B57 = =RANDBETWEEN(1,439) [cache: 99]
C57 = =IF(B57<=$B$164,$A$164,IF(B57<=$B$165,$A$165,IF(B57<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E57 = =RAND() [cache: 0.3870617310156498]
F57 = =IF(E57<$B$150,"S","U") [cache: 'S']
G57 = =RAND() [cache: 0.8908618878271796]
H57 = =IF(G57<IF(F57="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 57

~~~text
Baris 58
A58 = 53
B58 = =RANDBETWEEN(1,439) [cache: 7]
C58 = =IF(B58<=$B$164,$A$164,IF(B58<=$B$165,$A$165,IF(B58<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E58 = =RAND() [cache: 0.2748328159748631]
F58 = =IF(E58<$B$150,"S","U") [cache: 'S']
G58 = =RAND() [cache: 0.4093412928906236]
H58 = =IF(G58<IF(F58="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 58

~~~text
Baris 59
A59 = 54
B59 = =RANDBETWEEN(1,439) [cache: 226]
C59 = =IF(B59<=$B$164,$A$164,IF(B59<=$B$165,$A$165,IF(B59<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E59 = =RAND() [cache: 0.46426548902366205]
F59 = =IF(E59<$B$150,"S","U") [cache: 'U']
G59 = =RAND() [cache: 0.05873712206052428]
H59 = =IF(G59<IF(F59="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 59

~~~text
Baris 60
A60 = 55
B60 = =RANDBETWEEN(1,439) [cache: 157]
C60 = =IF(B60<=$B$164,$A$164,IF(B60<=$B$165,$A$165,IF(B60<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E60 = =RAND() [cache: 0.35338971588225376]
F60 = =IF(E60<$B$150,"S","U") [cache: 'S']
G60 = =RAND() [cache: 0.17414264470135166]
H60 = =IF(G60<IF(F60="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 60

~~~text
Baris 61
A61 = 56
B61 = =RANDBETWEEN(1,439) [cache: 143]
C61 = =IF(B61<=$B$164,$A$164,IF(B61<=$B$165,$A$165,IF(B61<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E61 = =RAND() [cache: 0.38064240972203767]
F61 = =IF(E61<$B$150,"S","U") [cache: 'S']
G61 = =RAND() [cache: 0.30544568379104464]
H61 = =IF(G61<IF(F61="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 61

~~~text
Baris 62
A62 = 57
B62 = =RANDBETWEEN(1,439) [cache: 212]
C62 = =IF(B62<=$B$164,$A$164,IF(B62<=$B$165,$A$165,IF(B62<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E62 = =RAND() [cache: 0.9487287686633269]
F62 = =IF(E62<$B$150,"S","U") [cache: 'U']
G62 = =RAND() [cache: 0.8393895664578729]
H62 = =IF(G62<IF(F62="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 62

~~~text
Baris 63
A63 = 58
B63 = =RANDBETWEEN(1,439) [cache: 14]
C63 = =IF(B63<=$B$164,$A$164,IF(B63<=$B$165,$A$165,IF(B63<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E63 = =RAND() [cache: 0.18252776692000883]
F63 = =IF(E63<$B$150,"S","U") [cache: 'S']
G63 = =RAND() [cache: 0.2241640567651182]
H63 = =IF(G63<IF(F63="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 63

~~~text
Baris 64
A64 = 59
B64 = =RANDBETWEEN(1,439) [cache: 302]
C64 = =IF(B64<=$B$164,$A$164,IF(B64<=$B$165,$A$165,IF(B64<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E64 = =RAND() [cache: 0.4354503215654625]
F64 = =IF(E64<$B$150,"S","U") [cache: 'U']
G64 = =RAND() [cache: 0.8166723212109488]
H64 = =IF(G64<IF(F64="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 64

~~~text
Baris 65
A65 = 60
B65 = =RANDBETWEEN(1,439) [cache: 103]
C65 = =IF(B65<=$B$164,$A$164,IF(B65<=$B$165,$A$165,IF(B65<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E65 = =RAND() [cache: 0.5276220068950187]
F65 = =IF(E65<$B$150,"S","U") [cache: 'U']
G65 = =RAND() [cache: 0.43637097362785904]
H65 = =IF(G65<IF(F65="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 65

~~~text
Baris 66
A66 = 61
B66 = =RANDBETWEEN(1,439) [cache: 409]
C66 = =IF(B66<=$B$164,$A$164,IF(B66<=$B$165,$A$165,IF(B66<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E66 = =RAND() [cache: 0.9930319110623652]
F66 = =IF(E66<$B$150,"S","U") [cache: 'U']
G66 = =RAND() [cache: 0.08130965179904281]
H66 = =IF(G66<IF(F66="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 66

~~~text
Baris 67
A67 = 62
B67 = =RANDBETWEEN(1,439) [cache: 96]
C67 = =IF(B67<=$B$164,$A$164,IF(B67<=$B$165,$A$165,IF(B67<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E67 = =RAND() [cache: 0.6839338068177095]
F67 = =IF(E67<$B$150,"S","U") [cache: 'U']
G67 = =RAND() [cache: 0.9331819728646612]
H67 = =IF(G67<IF(F67="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 67

~~~text
Baris 68
A68 = 63
B68 = =RANDBETWEEN(1,439) [cache: 399]
C68 = =IF(B68<=$B$164,$A$164,IF(B68<=$B$165,$A$165,IF(B68<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E68 = =RAND() [cache: 0.30120859190474925]
F68 = =IF(E68<$B$150,"S","U") [cache: 'S']
G68 = =RAND() [cache: 0.3673096341312495]
H68 = =IF(G68<IF(F68="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 68

~~~text
Baris 69
A69 = 64
B69 = =RANDBETWEEN(1,439) [cache: 316]
C69 = =IF(B69<=$B$164,$A$164,IF(B69<=$B$165,$A$165,IF(B69<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E69 = =RAND() [cache: 0.9276057329734735]
F69 = =IF(E69<$B$150,"S","U") [cache: 'U']
G69 = =RAND() [cache: 0.03626998703181661]
H69 = =IF(G69<IF(F69="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 69

~~~text
Baris 70
A70 = 65
B70 = =RANDBETWEEN(1,439) [cache: 50]
C70 = =IF(B70<=$B$164,$A$164,IF(B70<=$B$165,$A$165,IF(B70<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E70 = =RAND() [cache: 0.7258273782997261]
F70 = =IF(E70<$B$150,"S","U") [cache: 'U']
G70 = =RAND() [cache: 0.145782324130325]
H70 = =IF(G70<IF(F70="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 70

~~~text
Baris 71
A71 = 66
B71 = =RANDBETWEEN(1,439) [cache: 30]
C71 = =IF(B71<=$B$164,$A$164,IF(B71<=$B$165,$A$165,IF(B71<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E71 = =RAND() [cache: 0.6658068127220029]
F71 = =IF(E71<$B$150,"S","U") [cache: 'U']
G71 = =RAND() [cache: 0.979462650582674]
H71 = =IF(G71<IF(F71="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 71

~~~text
Baris 72
A72 = 67
B72 = =RANDBETWEEN(1,439) [cache: 80]
C72 = =IF(B72<=$B$164,$A$164,IF(B72<=$B$165,$A$165,IF(B72<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E72 = =RAND() [cache: 0.13046738217943843]
F72 = =IF(E72<$B$150,"S","U") [cache: 'S']
G72 = =RAND() [cache: 0.46624761566542117]
H72 = =IF(G72<IF(F72="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 72

~~~text
Baris 73
A73 = 68
B73 = =RANDBETWEEN(1,439) [cache: 429]
C73 = =IF(B73<=$B$164,$A$164,IF(B73<=$B$165,$A$165,IF(B73<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E73 = =RAND() [cache: 0.13697489997493584]
F73 = =IF(E73<$B$150,"S","U") [cache: 'S']
G73 = =RAND() [cache: 0.22719775643330598]
H73 = =IF(G73<IF(F73="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 73

~~~text
Baris 74
A74 = 69
B74 = =RANDBETWEEN(1,439) [cache: 324]
C74 = =IF(B74<=$B$164,$A$164,IF(B74<=$B$165,$A$165,IF(B74<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E74 = =RAND() [cache: 0.7490237643017013]
F74 = =IF(E74<$B$150,"S","U") [cache: 'U']
G74 = =RAND() [cache: 0.1867854066203133]
H74 = =IF(G74<IF(F74="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 74

~~~text
Baris 75
A75 = 70
B75 = =RANDBETWEEN(1,439) [cache: 14]
C75 = =IF(B75<=$B$164,$A$164,IF(B75<=$B$165,$A$165,IF(B75<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E75 = =RAND() [cache: 0.4963545902008273]
F75 = =IF(E75<$B$150,"S","U") [cache: 'U']
G75 = =RAND() [cache: 0.03440402962078004]
H75 = =IF(G75<IF(F75="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 75

~~~text
Baris 76
A76 = 71
B76 = =RANDBETWEEN(1,439) [cache: 31]
C76 = =IF(B76<=$B$164,$A$164,IF(B76<=$B$165,$A$165,IF(B76<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E76 = =RAND() [cache: 0.5555062373196895]
F76 = =IF(E76<$B$150,"S","U") [cache: 'U']
G76 = =RAND() [cache: 0.3193397759759322]
H76 = =IF(G76<IF(F76="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 76

~~~text
Baris 77
A77 = 72
B77 = =RANDBETWEEN(1,439) [cache: 115]
C77 = =IF(B77<=$B$164,$A$164,IF(B77<=$B$165,$A$165,IF(B77<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E77 = =RAND() [cache: 0.7603553437581615]
F77 = =IF(E77<$B$150,"S","U") [cache: 'U']
G77 = =RAND() [cache: 0.36560675169738366]
H77 = =IF(G77<IF(F77="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 77

~~~text
Baris 78
A78 = 73
B78 = =RANDBETWEEN(1,439) [cache: 84]
C78 = =IF(B78<=$B$164,$A$164,IF(B78<=$B$165,$A$165,IF(B78<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E78 = =RAND() [cache: 0.683932009250555]
F78 = =IF(E78<$B$150,"S","U") [cache: 'U']
G78 = =RAND() [cache: 0.657167086555863]
H78 = =IF(G78<IF(F78="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 78

~~~text
Baris 79
A79 = 74
B79 = =RANDBETWEEN(1,439) [cache: 354]
C79 = =IF(B79<=$B$164,$A$164,IF(B79<=$B$165,$A$165,IF(B79<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E79 = =RAND() [cache: 0.1812924771705975]
F79 = =IF(E79<$B$150,"S","U") [cache: 'S']
G79 = =RAND() [cache: 0.8170593966986305]
H79 = =IF(G79<IF(F79="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 79

~~~text
Baris 80
A80 = 75
B80 = =RANDBETWEEN(1,439) [cache: 158]
C80 = =IF(B80<=$B$164,$A$164,IF(B80<=$B$165,$A$165,IF(B80<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E80 = =RAND() [cache: 0.15666103103724582]
F80 = =IF(E80<$B$150,"S","U") [cache: 'S']
G80 = =RAND() [cache: 0.6497961099338955]
H80 = =IF(G80<IF(F80="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 80

~~~text
Baris 81
A81 = 76
B81 = =RANDBETWEEN(1,439) [cache: 80]
C81 = =IF(B81<=$B$164,$A$164,IF(B81<=$B$165,$A$165,IF(B81<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E81 = =RAND() [cache: 0.40880460867099366]
F81 = =IF(E81<$B$150,"S","U") [cache: 'U']
G81 = =RAND() [cache: 0.39424035467346097]
H81 = =IF(G81<IF(F81="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 81

~~~text
Baris 82
A82 = 77
B82 = =RANDBETWEEN(1,439) [cache: 104]
C82 = =IF(B82<=$B$164,$A$164,IF(B82<=$B$165,$A$165,IF(B82<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E82 = =RAND() [cache: 0.4176857297458294]
F82 = =IF(E82<$B$150,"S","U") [cache: 'U']
G82 = =RAND() [cache: 0.05134208476206892]
H82 = =IF(G82<IF(F82="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 82

~~~text
Baris 83
A83 = 78
B83 = =RANDBETWEEN(1,439) [cache: 406]
C83 = =IF(B83<=$B$164,$A$164,IF(B83<=$B$165,$A$165,IF(B83<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E83 = =RAND() [cache: 0.44244860648873574]
F83 = =IF(E83<$B$150,"S","U") [cache: 'U']
G83 = =RAND() [cache: 0.5981317794059685]
H83 = =IF(G83<IF(F83="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 83

~~~text
Baris 84
A84 = 79
B84 = =RANDBETWEEN(1,439) [cache: 111]
C84 = =IF(B84<=$B$164,$A$164,IF(B84<=$B$165,$A$165,IF(B84<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E84 = =RAND() [cache: 0.31382132875663504]
F84 = =IF(E84<$B$150,"S","U") [cache: 'S']
G84 = =RAND() [cache: 0.46384150873703256]
H84 = =IF(G84<IF(F84="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 84

~~~text
Baris 85
A85 = 80
B85 = =RANDBETWEEN(1,439) [cache: 129]
C85 = =IF(B85<=$B$164,$A$164,IF(B85<=$B$165,$A$165,IF(B85<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E85 = =RAND() [cache: 0.6938488408497059]
F85 = =IF(E85<$B$150,"S","U") [cache: 'U']
G85 = =RAND() [cache: 0.5905499292765536]
H85 = =IF(G85<IF(F85="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 85

~~~text
Baris 86
A86 = 81
B86 = =RANDBETWEEN(1,439) [cache: 155]
C86 = =IF(B86<=$B$164,$A$164,IF(B86<=$B$165,$A$165,IF(B86<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E86 = =RAND() [cache: 0.3091399063769813]
F86 = =IF(E86<$B$150,"S","U") [cache: 'S']
G86 = =RAND() [cache: 0.501779362294267]
H86 = =IF(G86<IF(F86="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 86

~~~text
Baris 87
A87 = 82
B87 = =RANDBETWEEN(1,439) [cache: 387]
C87 = =IF(B87<=$B$164,$A$164,IF(B87<=$B$165,$A$165,IF(B87<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E87 = =RAND() [cache: 0.9761908237785503]
F87 = =IF(E87<$B$150,"S","U") [cache: 'U']
G87 = =RAND() [cache: 0.683398630750298]
H87 = =IF(G87<IF(F87="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 87

~~~text
Baris 88
A88 = 83
B88 = =RANDBETWEEN(1,439) [cache: 353]
C88 = =IF(B88<=$B$164,$A$164,IF(B88<=$B$165,$A$165,IF(B88<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E88 = =RAND() [cache: 0.6681855856452944]
F88 = =IF(E88<$B$150,"S","U") [cache: 'U']
G88 = =RAND() [cache: 0.7602021544788933]
H88 = =IF(G88<IF(F88="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 88

~~~text
Baris 89
A89 = 84
B89 = =RANDBETWEEN(1,439) [cache: 53]
C89 = =IF(B89<=$B$164,$A$164,IF(B89<=$B$165,$A$165,IF(B89<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E89 = =RAND() [cache: 0.2751482710115035]
F89 = =IF(E89<$B$150,"S","U") [cache: 'S']
G89 = =RAND() [cache: 0.2697227519385863]
H89 = =IF(G89<IF(F89="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 89

~~~text
Baris 90
A90 = 85
B90 = =RANDBETWEEN(1,439) [cache: 299]
C90 = =IF(B90<=$B$164,$A$164,IF(B90<=$B$165,$A$165,IF(B90<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E90 = =RAND() [cache: 0.4419491886762734]
F90 = =IF(E90<$B$150,"S","U") [cache: 'U']
G90 = =RAND() [cache: 0.3057883052887208]
H90 = =IF(G90<IF(F90="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 90

~~~text
Baris 91
A91 = 86
B91 = =RANDBETWEEN(1,439) [cache: 259]
C91 = =IF(B91<=$B$164,$A$164,IF(B91<=$B$165,$A$165,IF(B91<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E91 = =RAND() [cache: 0.015461847412828633]
F91 = =IF(E91<$B$150,"S","U") [cache: 'S']
G91 = =RAND() [cache: 0.758097343333351]
H91 = =IF(G91<IF(F91="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 91

~~~text
Baris 92
A92 = 87
B92 = =RANDBETWEEN(1,439) [cache: 397]
C92 = =IF(B92<=$B$164,$A$164,IF(B92<=$B$165,$A$165,IF(B92<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E92 = =RAND() [cache: 0.8559235755756512]
F92 = =IF(E92<$B$150,"S","U") [cache: 'U']
G92 = =RAND() [cache: 0.9156686352768243]
H92 = =IF(G92<IF(F92="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 92

~~~text
Baris 93
A93 = 88
B93 = =RANDBETWEEN(1,439) [cache: 371]
C93 = =IF(B93<=$B$164,$A$164,IF(B93<=$B$165,$A$165,IF(B93<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E93 = =RAND() [cache: 0.15085418250710936]
F93 = =IF(E93<$B$150,"S","U") [cache: 'S']
G93 = =RAND() [cache: 0.0664789263648935]
H93 = =IF(G93<IF(F93="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 93

~~~text
Baris 94
A94 = 89
B94 = =RANDBETWEEN(1,439) [cache: 100]
C94 = =IF(B94<=$B$164,$A$164,IF(B94<=$B$165,$A$165,IF(B94<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E94 = =RAND() [cache: 0.7259615666125033]
F94 = =IF(E94<$B$150,"S","U") [cache: 'U']
G94 = =RAND() [cache: 0.4611338636509772]
H94 = =IF(G94<IF(F94="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 94

~~~text
Baris 95
A95 = 90
B95 = =RANDBETWEEN(1,439) [cache: 221]
C95 = =IF(B95<=$B$164,$A$164,IF(B95<=$B$165,$A$165,IF(B95<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E95 = =RAND() [cache: 0.7003115813220805]
F95 = =IF(E95<$B$150,"S","U") [cache: 'U']
G95 = =RAND() [cache: 0.35572572200588937]
H95 = =IF(G95<IF(F95="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 95

~~~text
Baris 96
A96 = 91
B96 = =RANDBETWEEN(1,439) [cache: 280]
C96 = =IF(B96<=$B$164,$A$164,IF(B96<=$B$165,$A$165,IF(B96<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E96 = =RAND() [cache: 0.48572790022461476]
F96 = =IF(E96<$B$150,"S","U") [cache: 'U']
G96 = =RAND() [cache: 0.1426387629068424]
H96 = =IF(G96<IF(F96="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 96

~~~text
Baris 97
A97 = 92
B97 = =RANDBETWEEN(1,439) [cache: 414]
C97 = =IF(B97<=$B$164,$A$164,IF(B97<=$B$165,$A$165,IF(B97<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E97 = =RAND() [cache: 0.40575841531468404]
F97 = =IF(E97<$B$150,"S","U") [cache: 'U']
G97 = =RAND() [cache: 0.9119601590750638]
H97 = =IF(G97<IF(F97="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 97

~~~text
Baris 98
A98 = 93
B98 = =RANDBETWEEN(1,439) [cache: 234]
C98 = =IF(B98<=$B$164,$A$164,IF(B98<=$B$165,$A$165,IF(B98<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E98 = =RAND() [cache: 0.15767879033793286]
F98 = =IF(E98<$B$150,"S","U") [cache: 'S']
G98 = =RAND() [cache: 0.39708541500546013]
H98 = =IF(G98<IF(F98="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 98

~~~text
Baris 99
A99 = 94
B99 = =RANDBETWEEN(1,439) [cache: 302]
C99 = =IF(B99<=$B$164,$A$164,IF(B99<=$B$165,$A$165,IF(B99<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E99 = =RAND() [cache: 0.5962675576700449]
F99 = =IF(E99<$B$150,"S","U") [cache: 'U']
G99 = =RAND() [cache: 0.4441753278332492]
H99 = =IF(G99<IF(F99="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 99

~~~text
Baris 100
A100 = 95
B100 = =RANDBETWEEN(1,439) [cache: 260]
C100 = =IF(B100<=$B$164,$A$164,IF(B100<=$B$165,$A$165,IF(B100<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E100 = =RAND() [cache: 0.11554399013426686]
F100 = =IF(E100<$B$150,"S","U") [cache: 'S']
G100 = =RAND() [cache: 0.7606423963229987]
H100 = =IF(G100<IF(F100="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 100

~~~text
Baris 101
A101 = 96
B101 = =RANDBETWEEN(1,439) [cache: 340]
C101 = =IF(B101<=$B$164,$A$164,IF(B101<=$B$165,$A$165,IF(B101<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Non-Statistik']
E101 = =RAND() [cache: 0.22624840765372434]
F101 = =IF(E101<$B$150,"S","U") [cache: 'S']
G101 = =RAND() [cache: 0.31080790515588796]
H101 = =IF(G101<IF(F101="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 101

~~~text
Baris 102
A102 = 97
B102 = =RANDBETWEEN(1,439) [cache: 2]
C102 = =IF(B102<=$B$164,$A$164,IF(B102<=$B$165,$A$165,IF(B102<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E102 = =RAND() [cache: 0.5342503163184017]
F102 = =IF(E102<$B$150,"S","U") [cache: 'U']
G102 = =RAND() [cache: 0.13176784409385633]
H102 = =IF(G102<IF(F102="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 102

~~~text
Baris 103
A103 = 98
B103 = =RANDBETWEEN(1,439) [cache: 301]
C103 = =IF(B103<=$B$164,$A$164,IF(B103<=$B$165,$A$165,IF(B103<=$B$166,$A$166,$A$167))) [cache: 'Perempuan & Statistik']
E103 = =RAND() [cache: 0.0652149965941573]
F103 = =IF(E103<$B$150,"S","U") [cache: 'S']
G103 = =RAND() [cache: 0.5834391330446353]
H103 = =IF(G103<IF(F103="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Ya']
~~~

## Butir 103

~~~text
Baris 104
A104 = 99
B104 = =RANDBETWEEN(1,439) [cache: 132]
C104 = =IF(B104<=$B$164,$A$164,IF(B104<=$B$165,$A$165,IF(B104<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Non-Statistik']
E104 = =RAND() [cache: 0.4809370748990599]
F104 = =IF(E104<$B$150,"S","U") [cache: 'U']
G104 = =RAND() [cache: 0.9165566288240602]
H104 = =IF(G104<IF(F104="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 104

~~~text
Baris 105
A105 = 100
B105 = =RANDBETWEEN(1,439) [cache: 49]
C105 = =IF(B105<=$B$164,$A$164,IF(B105<=$B$165,$A$165,IF(B105<=$B$166,$A$166,$A$167))) [cache: 'Laki-laki & Statistik']
E105 = =RAND() [cache: 0.3885269272553378]
F105 = =IF(E105<$B$150,"S","U") [cache: 'S']
G105 = =RAND() [cache: 0.7377773145084866]
H105 = =IF(G105<IF(F105="S",$B$152,$B$153),"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 105

~~~text
Baris 108
A108 = 1. BASIC PROBABILITY
~~~

## Butir 106

~~~text
Baris 109
A109 = Total kartu (T)
B109 = 52
~~~

## Butir 107

~~~text
Baris 110
A110 = Kartu wajah J, Q, K (X)
B110 = 12
~~~

## Butir 108

~~~text
Baris 111
A111 = P(kartu wajah) = X / T
B111 = =B110/B109 [cache: 0.23076923076923078]
~~~

## Butir 109

~~~text
Baris 113
A113 = Frekuensi
B113 = Ambil Statistik
C113 = Tidak Ambil Statistik
D113 = Total
~~~

## Butir 110

~~~text
Baris 114
A114 = Laki-laki
B114 = 84
C114 = 145
D114 = =SUM(B114:C114) [cache: 229]
~~~

## Butir 111

~~~text
Baris 115
A115 = Perempuan
B115 = 76
C115 = 134
D115 = =SUM(B115:C115) [cache: 210]
~~~

## Butir 112

~~~text
Baris 116
A116 = Total
B116 = =SUM(B114:B115) [cache: 160]
C116 = =SUM(C114:C115) [cache: 279]
D116 = =SUM(D114:D115) [cache: 439]
~~~

## Butir 113

~~~text
Baris 117
A117 = P(Laki-laki ambil Statistik) = 84 / 439
B117 = =B114/D116 [cache: 0.19134396355353075]
~~~

## Butir 114

~~~text
Baris 119
A119 = 2. JOINT & MARGINAL PROBABILITY
~~~

## Butir 115

~~~text
Baris 120
A120 = Peluang gabungan
B120 = Ambil Statistik
C120 = Tidak Ambil Statistik
D120 = Marginal
~~~

## Butir 116

~~~text
Baris 121
A121 = Laki-laki
B121 = =B114/$D$116 [cache: 0.19134396355353075]
C121 = =C114/$D$116 [cache: 0.33029612756264237]
D121 = =SUM(B121:C121) [cache: 0.5216400911161732]
~~~

## Butir 117

~~~text
Baris 122
A122 = Perempuan
B122 = =B115/$D$116 [cache: 0.17312072892938496]
C122 = =C115/$D$116 [cache: 0.3052391799544419]
D122 = =SUM(B122:C122) [cache: 0.47835990888382685]
~~~

## Butir 118

~~~text
Baris 123
A123 = Marginal
B123 = =SUM(B121:B122) [cache: 0.3644646924829157]
C123 = =SUM(C121:C122) [cache: 0.6355353075170842]
D123 = =SUM(D121:D122) [cache: 1]
~~~

## Butir 119

~~~text
Baris 124
A124 = P(Laki-laki dan Statistik)  [joint]
B124 = =B121 [cache: 0.19134396355353075]
~~~

## Butir 120

~~~text
Baris 125
A125 = P(Statistik)  [marginal]
B125 = =B121+B122 [cache: 0.3644646924829157]
~~~

## Butir 121

~~~text
Baris 126
A126 = P(Laki-laki)  [marginal]
B126 = =B121+C121 [cache: 0.5216400911161732]
~~~

## Butir 122

~~~text
Baris 128
A128 = 3. ADDITION RULE
~~~

## Butir 123

~~~text
Baris 129
A129 = P(Laki-laki atau Statistik) = P(L) + P(S) − P(L dan S)
B129 = =B126+B125-B124 [cache: 0.6947608200455581]
~~~

## Butir 124

~~~text
Baris 131
A131 = 4. CONDITIONAL PROBABILITY
~~~

## Butir 125

~~~text
Baris 132
A132 = P(Statistik | Laki-laki) = P(L dan S) / P(L)
B132 = =B124/B126 [cache: 0.3668122270742358]
~~~

## Butir 126

~~~text
Baris 133
A133 = P(AC)
B133 = 0.7
~~~

## Butir 127

~~~text
Baris 134
A134 = P(CD)
B134 = 0.4
~~~

## Butir 128

~~~text
Baris 135
A135 = P(AC dan CD)
B135 = 0.2
~~~

## Butir 129

~~~text
Baris 136
A136 = P(CD | AC) = P(AC dan CD) / P(AC)
B136 = =B135/B133 [cache: 0.28571428571428575]
~~~

## Butir 130

~~~text
Baris 137
A137 = Independen? P(CD | AC) = P(CD)
B137 = =IF(ABS(B136-B134)<0.000001,"Ya","Tidak") [cache: 'Tidak']
~~~

## Butir 131

~~~text
Baris 139
A139 = 5. MULTIPLICATION RULE
~~~

## Butir 132

~~~text
Baris 140
A140 = P(AC dan CD) = P(CD | AC) × P(AC)
B140 = =B136*B133 [cache: 0.2]
~~~

## Butir 133

~~~text
Baris 141
A141 = Anggota Demokrat
B141 = 5
~~~

## Butir 134

~~~text
Baris 142
A142 = Anggota Republik
B142 = 4
~~~

## Butir 135

~~~text
Baris 143
A143 = Anggota Independen
B143 = 3
~~~

## Butir 136

~~~text
Baris 144
A144 = Total anggota
B144 = =SUM(B141:B143) [cache: 12]
~~~

## Butir 137

~~~text
Baris 145
A145 = P(Demokrat)
B145 = =B141/B144 [cache: 0.4166666666666667]
~~~

## Butir 138

~~~text
Baris 146
A146 = P(Independen | Demokrat)  [tanpa pengembalian]
B146 = =B143/(B144-1) [cache: 0.2727272727272727]
~~~

## Butir 139

~~~text
Baris 147
A147 = P(Demokrat lalu Independen) = P(I | D) × P(D)
B147 = =B146*B145 [cache: 0.11363636363636363]
~~~

## Butir 140

~~~text
Baris 149
A149 = 6. BAYES' THEOREM
~~~

## Butir 141

~~~text
Baris 150
A150 = P(S) — sumur berhasil (prior)
B150 = 0.4
~~~

## Butir 142

~~~text
Baris 151
A151 = P(U) — sumur gagal
B151 = =1-B150
~~~

## Butir 143

~~~text
Baris 152
A152 = P(D | S)
B152 = 0.6
~~~

## Butir 144

~~~text
Baris 153
A153 = P(D | U)
B153 = 0.2
~~~

## Butir 145

~~~text
Baris 155
A155 = Kejadian
B155 = Prior P(Bi)
C155 = Bersyarat P(D | Bi)
D155 = Gabungan P(D dan Bi)
E155 = Revisi P(Bi | D)
~~~

## Butir 146

~~~text
Baris 156
A156 = S — berhasil
B156 = =B150 [cache: 0.4]
C156 = =B152 [cache: 0.6]
D156 = =B156*C156
E156 = =D156/$D$158
~~~

## Butir 147

~~~text
Baris 157
A157 = U — gagal
B157 = =B151 [cache: '=1-B150']
C157 = =B153 [cache: 0.2]
D157 = =B157*C157
E157 = =D157/$D$158
~~~

## Butir 148

~~~text
Baris 158
A158 = Total
B158 = =SUM(B156:B157)
D158 = =SUM(D156:D157)
E158 = =SUM(E156:E157)
~~~

## Butir 149

~~~text
Baris 160
A160 = P(S | D) — rumus Bayes langsung
B160 = =(B152*B150)/(B152*B150+B153*B151)
~~~

## Butir 150

~~~text
Baris 162
A162 = 7. SIMULASI — EMPIRIS vs TEORITIS
~~~

## Butir 151

~~~text
Baris 163
A163 = Kategori (Simulasi A)
B163 = Batas atas nomor
C163 = Frekuensi
D163 = Peluang empiris
E163 = Peluang teoritis
F163 = Selisih
~~~

## Butir 152

~~~text
Baris 164
A164 = Laki-laki & Statistik
B164 = =B114 [cache: 84]
C164 = =COUNTIF($C$6:$C$105;A164)
D164 = =C164/COUNT($A$6:$A$105) [cache: '#VALUE!']
E164 = =B121 [cache: 0.19134396355353075]
F164 = =D164-E164
~~~

## Butir 153

~~~text
Baris 165
A165 = Laki-laki & Non-Statistik
B165 = =B164+C114 [cache: 229]
C165 = =COUNTIF($C$6:$C$105;A165)
D165 = =C165/COUNT($A$6:$A$105) [cache: '#VALUE!']
E165 = =C121 [cache: 0.33029612756264237]
F165 = =D165-E165
~~~

## Butir 154

~~~text
Baris 166
A166 = Perempuan & Statistik
B166 = =B165+B115 [cache: 305]
C166 = =COUNTIF($C$6:$C$105;A166)
D166 = =C166/COUNT($A$6:$A$105) [cache: '#VALUE!']
E166 = =B122 [cache: 0.17312072892938496]
F166 = =D166-E166
~~~

## Butir 155

~~~text
Baris 167
A167 = Perempuan & Non-Statistik
B167 = =B166+C115 [cache: 439]
C167 = =COUNTIF($C$6:$C$105;A167)
D167 = =C167/COUNT($A$6:$A$105) [cache: '#VALUE!']
E167 = =C122 [cache: 0.3052391799544419]
F167 = =D167-E167
~~~

## Butir 156

~~~text
Baris 170
A170 = Ukuran
B170 = Empiris
C170 = Teoritis
D170 = Selisih
~~~

## Butir 157

~~~text
Baris 171
A171 = P(Laki-laki atau Statistik)
B171 = =(C164+C165+C166)/COUNT($A$6:$A$105)
C171 = =B129 [cache: 0.6947608200455581]
D171 = =B171-C171
~~~

## Butir 158

~~~text
Baris 172
A172 = P(Statistik | Laki-laki)
B172 = =C164/(C164+C165)
C172 = =B132 [cache: 0.3668122270742358]
D172 = =B172-C172
~~~

## Butir 159

~~~text
Baris 173
A173 = P(S) — Bayes prior
B173 = =COUNTIF($F$6:$F$105;"S")/COUNT($A$6:$A$105)
C173 = =B150
D173 = =B173-C173
~~~

## Butir 160

~~~text
Baris 174
A174 = P(D) — peluang dites
B174 = =COUNTIF($H$6:$H$105;"Ya")/COUNT($A$6:$A$105)
C174 = =D158 [cache: '=SUM(D156:D157)']
D174 = =B174-C174
~~~

## Butir 161

~~~text
Baris 175
A175 = P(S | D) — Bayes revisi
B175 = =COUNTIFS($F$6:$F$105;"S";$H$6:$H$105;"Ya")/COUNTIF($H$6:$H$105;"Ya")
C175 = =E156 [cache: '=D156/$D$158']
D175 = =B175-C175
~~~
