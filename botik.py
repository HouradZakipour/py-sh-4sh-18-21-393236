






from math import ceil

while True:

    print("khosh amadid")

    while True:

        menu_botik = input("1.tshert (1.zanane  2.mardane)    2.palto (1.zanane  2.mardane)    3.shalvar (1.zanane 2.mardane)   4.kolah (1.mardane  2.zanane)    5.hodi (1.zanane  2.mardane)   6. ertebat bama   7.exit:")

        match menu_botik:
            case "1":
                menu_tshert = input("1.tshert zanane    2.tshert mardane    3.exit:")

                match menu_tshert:
                    case "1":
                        
                        size_tshert_zanane = input("1.xs  2.s  3.m  4.l  5.xl  6.xxl  7.xxxl 8.exit:")

                        match size_tshert_zanane:
                            case "1":
                                
                                rang_tshert_zanane_xs = input("1.abi 1.000.000    2.ghermez 1.400.000    3.sabz 1.100.000    4.sefid 2.000.000    5.meshki 1.900.000    6.sorti 1.700.000    7.zard 1.900.000  8.exit")

                                match rang_tshert_zanane_xs:
                                    case "1":

                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))

                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1000000 * 1.1

                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)

                                        print(mablagh_tshert_zanane_abi_saf)
                                        break

                                    case "2":
                                
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1400000 * 1.1
                                
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break

                                    case "3":
                                
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1000000 * 1.1
                                
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break

                                    case "4":
                                
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2000000 * 1.1
                                
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break

                                    case "5":
                                
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 1900000 * 1.1
                                
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break

                                    case "6":
                                
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 1700000 * 1.1
                                
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break

                                    case "7":
                                
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 1900000 * 1.1
                                
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break

                                    case "8":
                                        break

                            case "2":

                                rang_tshert_zanane_s = input("1.abi 1.200.000    2.ghermez 1.500.000    3.sabz 1.200.000    4.sefid 2.3000.000    5.meshki 2.000.000    6.sorti 1.900.000    7.zard 2.000.000  8.exit")

                                match rang_tshert_zanane_s:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1200000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1500000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1200000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2300000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2000000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 1900000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2000000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":

                                        break
                                    
                            case "3":


                                rabg_tshert_zanane_m = input("1.abi 1.300.000    2.ghermez 1.600.000    3.sabz 1.300.000    4.sefid 2.4000.000    5.meshki 2.100.000    6.sorti 2000000    7.zard 2.100.000  8.exit")

                                match rabg_tshert_zanane_m:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1300000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1300000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2400000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2100000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 2000000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2100000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "4":

                                rang_tshert_zanane_l = input("1.abi 1.400.000    2.ghermez 1.700.000    3.sabz 1.400.000    4.sefid 2.5000.000    5.meshki 2.200.000    6.sorti 2100000    7.zard 2.200.000  8.exit")

                                match rang_tshert_zanane_l:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1400000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1400000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2500000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2200000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 2100000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2200000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "5":

                                rang_tshert_zanane_xl = input("1.abi 1.500.000    2.ghermez 1.800.000    3.sabz 1.500.000    4.sefid 2.6000.000    5.meshki 2.300.000    6.sorti 2200000    7.zard 2.300.000  8.exit")

                                match rang_tshert_zanane_xl:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1500000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1800000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1500000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2600000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2300000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 2200000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2300000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "6":

                                rang_tshert_zanane_xxl = input("1.abi 1.600.000    2.ghermez 1.900.000    3.sabz 1.600.000    4.sefid 2.7000.000    5.meshki 2.400.000    6.sorti 2300000    7.zard 2.400.000  8.exit")

                                match rang_tshert_zanane_xxl:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1900000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2700000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2400000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 2300000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2400000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "7":

                                rang_tshert_zanane_xxxl = input("1.abi 1.600.000    2.ghermez 1.900.000    3.sabz 1.600.000    4.sefid 2.7000.000    5.meshki 2.400.000    6.sorti 2300000    7.zard 2.400.000  8.exit")

                                match rang_tshert_zanane_xxxl:

                                    case "1":
                                    
                                        tedad_tshert_zanane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_abi = tedad_tshert_zanane_abi * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_abi_saf = ceil(mablagh_tshert_zanane_abi)
                                    
                                        print(mablagh_tshert_zanane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_zanane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_ghermez = tedad_tshert_zanane_ghermez * 1900000 * 1.1
                                    
                                        mablagh_tshert_zanane_ghermez_saf = ceil(mablagh_tshert_zanane_ghermez)
                                    
                                        print(mablagh_tshert_zanane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_zanane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sabz = tedad_tshert_zanane_sabz * 1600000 * 1.1
                                    
                                        mablagh_tshert_zanane_sabz_saf = ceil(mablagh_tshert_zanane_sabz)
                                    
                                        print(mablagh_tshert_zanane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_zanane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sefid = tedad_tshert_zanane_sefid * 2700000 * 1.1
                                    
                                        mablagh_tshert_zanane_sefid_saf = ceil(mablagh_tshert_zanane_sefid)
                                    
                                        print(mablagh_tshert_zanane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_zanane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_meshki = tedad_tshert_zanane_meshki * 2400000 * 1.1
                                    
                                        mablagh_tshert_zanane_meshki_saf = ceil(mablagh_tshert_zanane_meshki)
                                    
                                        print(mablagh_tshert_zanane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_zanane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_sorti = tedad_tshert_zanane_sorti * 2300000 * 1.1
                                    
                                        mablagh_tshert_zanane_sorti_saf = ceil(mablagh_tshert_zanane_sorti)
                                    
                                        print(mablagh_tshert_zanane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_zanane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_zanane_zard = tedad_tshert_zanane_zard * 2400000 * 1.1
                                    
                                        mablagh_tshert_zanane_zard_saf = ceil(mablagh_tshert_zanane_zard)
                                    
                                        print(mablagh_tshert_zanane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "8":
                                break

                    case "2":

                        size_tshert_mardane =  input("1.xs  2.s  3.m  4.l  5.xl  6.xxl  7.xxxl 8.exit:")

                        match size_tshert_mardane:
                            case "1":

                                rang_tshert_mardane_xs = input("1.abi 1.000.000    2.ghermez 1.100.000    3.sabz 1.000.000    4.sefid 1.300.000    5.meshki 1.100.000    6.sorti 1.200.000    7.zard 1.200.000  8.exit")

                                match rang_tshert_mardane_xs:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1000000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1100000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1000000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1100000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "2":

                                rang_tshert_mardane_s = input("1.abi 1.100.000    2.ghermez 1.200.000    3.sabz 1.100.000    4.sefid 1.400.000    5.meshki 1.200.000    6.sorti 1.300.000    7.zard 1.300.000  8.exit")

                                match rang_tshert_mardane_s:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1100000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1100000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "3":

                                rang_tshert_mardane_m = input("1.abi 1.200.000    2.ghermez 1.300.000    3.sabz 1.200.000    4.sefid 1.500.000    5.meshki 1.300.000    6.sorti 1.400.000    7.zard 1.400.000  8.exit")

                                match rang_tshert_mardane_m:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1200000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break
 
                            case "4":

                                rang_tshert_mardane_l = input("1.abi 1.300.000    2.ghermez 1.400.000    3.sabz 1.300.000    4.sefid 1.600.000    5.meshki 1.400.000    6.sorti 1.500.000    7.zard 1.500.000  8.exit")

                                match rang_tshert_mardane_l:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1300000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "5":

                                rang_tshert_mardane_xl = input("1.abi 1.400.000    2.ghermez 1.500.000    3.sabz 1.400.000    4.sefid 1.700.000    5.meshki 1.500.000    6.sorti 1.600.000    7.zard 1.600.000  8.exit") 

                                match rang_tshert_zanane_xl:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1400000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1700000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break
              
                            case "6":

                                rang_tshert_mardane_xxl = input("1.abi 1.500.000    2.ghermez 1.600.000    3.sabz 1.500.000    4.sefid 1.800.000    5.meshki 1.600.000    6.sorti 1.700.000    7.zard 1.700.000  8.exit")

                                match rang_tshert_mardane_xxl:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1500000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1800000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1700000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1700000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "7":

                                rang_tshert_mardane_xxxl = input("1.abi 1.600.000    2.ghermez 1.700.000    3.sabz 1.600.000    4.sefid 1.900.000    5.meshki 1.700.000    6.sorti 1.800.000    7.zard 1.800.000  8.exit")

                                match rang_tshert_mardane_xxxl:

                                    case "1":
                                    
                                        tedad_tshert_mardane_abi = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_abi = tedad_tshert_mardane_abi * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_abi_saf = ceil(mablagh_tshert_mardane_abi)
                                    
                                        print(mablagh_tshert_mardane_abi_saf)
                                        break
                                    
                                    case "2":
                                    
                                        tedad_tshert_mardane_ghermez = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_ghermez = tedad_tshert_mardane_ghermez * 1700000 * 1.1
                                    
                                        mablagh_tshert_mardane_ghermez_saf = ceil(mablagh_tshert_mardane_ghermez)
                                    
                                        print(mablagh_tshert_mardane_ghermez_saf)
                                        break
                                    
                                    case "3":
                                    
                                        tedad_tshert_mardane_sabz = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sabz = tedad_tshert_mardane_sabz * 1600000 * 1.1
                                    
                                        mablagh_tshert_mardane_sabz_saf = ceil(mablagh_tshert_mardane_sabz)
                                    
                                        print(mablagh_tshert_mardane_sabz_saf)
                                        break
                                    
                                    case "4":
                                    
                                        tedad_tshert_mardane_sefid = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sefid = tedad_tshert_mardane_sefid * 1900000 * 1.1
                                    
                                        mablagh_tshert_mardane_sefid_saf = ceil(mablagh_tshert_mardane_sefid)
                                    
                                        print(mablagh_tshert_mardane_sefid_saf)
                                        break
                                    
                                    case "5":
                                    
                                        tedad_tshert_mardane_meshki = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_meshki = tedad_tshert_mardane_meshki * 1700000 * 1.1
                                    
                                        mablagh_tshert_mardane_meshki_saf = ceil(mablagh_tshert_mardane_meshki)
                                    
                                        print(mablagh_tshert_mardane_meshki_saf)
                                        break
                                    
                                    case "6":
                                    
                                        tedad_tshert_mardane_sorti = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_sorti = tedad_tshert_mardane_sorti * 1800000 * 1.1
                                    
                                        mablagh_tshert_mardane_sorti_saf = ceil(mablagh_tshert_mardane_sorti)
                                    
                                        print(mablagh_tshert_mardane_sorti_saf)
                                        break
                                    
                                    case "7":
                                    
                                        tedad_tshert_mardane_zard = int(input("chand ta mikhay?"))
                                    
                                        mablagh_tshert_mardane_zard = tedad_tshert_mardane_zard * 1800000 * 1.1
                                    
                                        mablagh_tshert_mardane_zard_saf = ceil(mablagh_tshert_mardane_zard)
                                    
                                        print(mablagh_tshert_mardane_zard_saf)
                                        break
                                    
                                    case "8":
                                        break

                            case "8":
                                break

            case "2":

                menu_palto = input("1.zanane  2.mardane")

                match menu_palto:
                    case "1":

                        menu_palto_zanane = input("1.xs  2.s  3.m  4.l  5.xl  6.xxl  7.xxxl 8.exit:")

                        match menu_palto_zanane:
                            case "1":

                                rang_palto_zanane_xs = input("1.sabz  2.ghhvei  3.meshki  4.exit")

                                match rang_palto_zanane_xs:
                                    case "1":

                                        model_palto_zanane_xs_sabz = input("1.kotah 8.000.000    2.boland 8.500.000  3.exit")

                                        match model_palto_zanane_xs_sabz:
                                            case "1":

                                                tedad_palto_zanane_xs_sabz_kotah = int(input("chand ta mikhay?"))

                                                mablagh_tedad_palto_zanane_xs_sabz_kotah = tedad_palto_zanane_xs_sabz_kotah * 8000000 * 1.1

                                                mablagh_tedad_palto_zanane_xs_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_xs_sabz_kotah)

                                                print(mablagh_tedad_palto_zanane_xs_sabz_kotah_saf)
                                                break

                                            case "2":
                                                
                                                tedad_palto_zanane_xs_sabz_boland = int(input("chand ta mikhay?"))
                                                
                                                mablagh_tedad_palto_zanane_xs_sabz_boland = tedad_palto_zanane_xs_sabz_boland * 8500000 * 1.1
                                                
                                                mablagh_tedad_palto_zanane_xs_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_xs_sabz_boland)
                                                
                                                print(mablagh_tedad_palto_zanane_xs_sabz_boland_saf)
                                                break

                                            case "3":
                                                break
                                            
                                    case "2":

                                        model_palto_zanane_xs_ghahvei = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                        
                                        match model_palto_zanane_xs_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_xs_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xs_ghahvei_kotah = tedad_palto_zanane_xs_ghahvei_kotah * 8400000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xs_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_xs_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xs_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xs_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xs_ghahvei_boland = tedad_palto_zanane_xs_ghahvei_boland * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xs_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_xs_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xs_ghahvei_boland_saf)
                                                break

                                    case "3":

                                        model_palto_zanane_xs_meshki = input("1.kotah 8.2000.000    2.boland 8.700.000  3.exit")
                                        
                                        match model_palto_zanane_xs_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_xs_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xs_meshki_kotah = tedad_palto_zanane_xs_meshki_kotah * 8200000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xs_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_xs_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xs_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xs_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xs_meshki_boland = tedad_palto_zanane_xs_meshki_boland * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xs_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_xs_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xs_meshki_boland_saf)
                                                break

                                    case "4":
                                        break

                                                       
                            case "2":

                                rang_palto_zanane_s = input("1.sabz  2.ghhvei  3.meshki  4.exit")

                                match rang_palto_zanane_s:
                                    case "1":
                                
                                        model_palto_zanane_s_sabz = input("1.kotah 8.100.000    2.boland 8.600.000  3.exit")
                                
                                        match model_palto_zanane_s_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_s_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_s_sabz_kotah = tedad_palto_zanane_s_sabz_kotah * 8100000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_s_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_s_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_s_sabz_kotah_saf)
                                                break

                                            case "2":

                                                tedad_palto_zanane_s_sabz_boland = int(input("chand ta mikhay?"))
                                                
                                                mablagh_tedad_palto_zanane_s_sabz_boland = tedad_palto_zanane_s_sabz_boland * 8600000 * 1.1
                                                
                                                mablagh_tedad_palto_zanane_s_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_s_sabz_boland)
                                                
                                                print(mablagh_tedad_palto_zanane_s_sabz_boland_saf)
                                                break

                                    case "2":

                                        model_palto_zanane_s_ghahvei = input("1.kotah 8.200.000    2.boland 8.700.000  3.exit")
                                        
                                        match model_palto_zanane_s_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_s_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_s_ghahvei_kotah = tedad_palto_zanane_s_ghahvei_kotah * 8200000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_s_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_s_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_s_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_s_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_s_ghahvei_boland = tedad_palto_zanane_s_ghahvei_boland * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_s_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_s_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_s_ghahvei_boland_saf)
                                                break

                                            case "3":
                                                break

                                    case "3":
                                        
                                        model_palto_zanane_s_meshki = input("1.kotah 8.300.000    2.boland 8.800.000  3.exit")
                                        
                                        match model_palto_zanane_s_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_s_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_s_meshki_kotah = tedad_palto_zanane_s_meshki_kotah * 8300000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_s_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_s_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_s_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_s_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_s_meshki_boland = tedad_palto_zanane_s_meshki_boland * 8800000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_s_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_s_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_s_meshki_boland_saf)
                                                break

                                            case "3":
                                                break

                            case "3":

                                rang_palto_zanane_m = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_zanane_m:
                                    case "1":
                                
                                        model_palto_zanane_m_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_zanane_m_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_m_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_m_sabz_kotah = tedad_palto_zanane_m_sabz_kotah * 8100000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_m_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_m_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_m_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_zanane_m_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_m_sabz_boland = tedad_palto_zanane_m_sabz_boland * 8600000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_m_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_m_sabz_boland)
                                
                                                print(mablagh_tedad_palto_zanane_m_sabz_boland_saf)
                                                break

                                            case "3":
                                                break

                                    case "2":

                                        model_palto_zanane_m_ghahvei = input("1.kotah 8.500.000    2.boland 9.000.000  3.exit")
                                        
                                        match model_palto_zanane_m_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_m_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_m_ghahvei_kotah = tedad_palto_zanane_m_ghahvei_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_m_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_m_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_m_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_m_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_m_ghahvei_boland = tedad_palto_zanane_m_ghahvei_boland * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_m_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_m_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_m_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_zanane_m_meshki = input("1.kotah 8.600.000    2.boland 9.100.000  3.exit")
                                        
                                        match model_palto_zanane_m_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_m_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_m_meshki_kotah = tedad_palto_zanane_m_meshki_kotah * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_m_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_m_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_m_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_m_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_m_meshki_boland = tedad_palto_zanane_m_meshki_boland * 9100000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_m_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_m_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_m_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                            case "4":

                                rang_palto_zanane_l = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_zanane_l:
                                    case "1":
                                
                                        model_palto_zanane_l_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_zanane_l_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_l_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_l_sabz_kotah = tedad_palto_zanane_l_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_l_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_l_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_l_sabz_kotah_saf)
                                                break

                                            case "2":
                                        
                                                tedad_palto_zanane_l_sabz_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_l_sabz_boland = tedad_palto_zanane_l_sabz_boland * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_l_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_l_sabz_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_l_sabz_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_zanane_l_ghahvei = input("1.kotah 8.500.000    2.boland 9.000.000  3.exit")
                                        
                                        match model_palto_zanane_l_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_l_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_l_ghahvei_kotah = tedad_palto_zanane_l_sabz_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_l_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_l_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_l_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_l_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_l_ghahvei_boland = tedad_palto_zanane_l_ghahvei_boland * 9000000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_l_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_l_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_l_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_zanane_l_meshki = input("1.kotah 8.600.000    2.boland 9.100.000  3.exit")
                                        
                                        match model_palto_zanane_l_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_l_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_l_meshki_kotah = tedad_palto_zanane_l_meshki_kotah * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_l_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_l_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_l_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_l_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_l_meshki_boland = tedad_palto_zanane_l_meshki_boland * 9100000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_l_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_l_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_l_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                            case "5":

                                rang_palto_zanane_xl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                                            
                                match rang_palto_zanane_xl:
                                    
                                    case "1":
                                
                                        model_palto_zanane_xl_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_zanane_xl_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_xl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xl_sabz_kotah = tedad_palto_zanane_xl_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xl_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_xl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_xl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_zanane_xl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xl_sabz_boland = tedad_palto_zanane_xl_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xl_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_l_sabz_boland)
                                
                                                print(mablagh_tedad_palto_zanane_xl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_zanane_xl_ghahvei = input("1.kotah 8.500.000    2.boland 9.000.000  3.exit")
                                        
                                        match model_palto_zanane_xl_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_xl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xl_ghahvei_kotah = tedad_palto_zanane_xl_ghahvei_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_xl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xl_ghahvei_boland = tedad_palto_zanane_xl_ghahvei_boland * 9000000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_l_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":
                                        
                                        model_palto_zanane_xl_meshki = input("1.kotah 8.600.000    2.boland 9.100.000  3.exit")
                                        
                                        match model_palto_zanane_xl_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_xl_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xl_meshki_kotah = tedad_palto_zanane_xl_meshki_kotah * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xl_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_xl_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xl_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xl_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xl_meshki_boland = tedad_palto_zanane_xl_meshki_boland * 9100000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xl_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_l_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xl_meshki_boland_saf)
                                                break

                                    case "4":
                                        break                

                            case "6":

                                rang_palto_zanane_xxl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_zanane_xxl:
                                
                                    case "1":
                                
                                        model_palto_zanane_xxl_sabz = input("1.kotah 8.700.000    2.boland 9.400.000  3.exit")
                                
                                        match model_palto_zanane_xxl_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_xxl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xxl_sabz_kotah = tedad_palto_zanane_xxl_sabz_kotah * 8700000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xxl_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_xxl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_zanane_xxl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xxl_sabz_boland = tedad_palto_zanane_xl_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xxl_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_xxl_sabz_boland)
                                
                                                print(mablagh_tedad_palto_zanane_xxl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_zanane_xxl_ghahvei = input("1.kotah 8.800.000    2.boland 9.500.000  3.exit")
                                        
                                        match model_palto_zanane_xxl_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_zanane_xxl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxl_ghahvei_kotah = tedad_palto_zanane_xxl_ghahvei_kotah * 8800000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xxl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xxl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxl_ghahvei_boland = tedad_palto_zanane_xl_ghahvei_boland * 9400000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_xxl_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xxl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_zanane_xxl_meshki = input("1.kotah 8.900.000    2.boland 9.600.000  3.exit")
                                        
                                        match model_palto_zanane_xxl_meshki:
                                            case "1":
                                        
                                                tedad_palto_zanane_xxl_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxl_meshki_kotah = tedad_palto_zanane_xxl_meshki_kotah * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxl_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxl_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xxl_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xxl_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxl_meshki_boland = tedad_palto_zanane_xl_meshki_boland * 9400000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxl_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_xxl_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xxl_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

                            case "7":

                                rang_palto_zanane_xxxl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_zanane_xxxl:
                                
                                    case "1":
                                
                                        model_palto_zanane_xxxl_sabz = input("1.kotah 8.800.000    2.boland 9.500.000  3.exit")
                                
                                        match model_palto_zanane_xxxl_sabz:
                                            case "1":
                                
                                                tedad_palto_zanane_xxxl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xxxl_sabz_kotah = tedad_palto_zanane_xxxl_sabz_kotah * 8800000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xxxl_sabz_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxxl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_zanane_xxxl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_zanane_xxxl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_zanane_xxxl_sabz_boland = tedad_palto_zanane_xxxl_sabz_boland * 9500000 * 1.1
                                
                                                mablagh_tedad_palto_zanane_xxxl_sabz_boland_saf = ceil(mablagh_tedad_palto_zanane_xxxl_sabz_boland)
                                
                                                print(mablagh_tedad_palto_zanane_xxxl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_zanane_xxxl_ghahvei = input("1.kotah 8.900.000    2.boland 9.600.000  3.exit")
                                        
                                        match model_palto_zanane_xxxl_ghahvei :
                                            case "1":
                                        
                                                tedad_palto_zanane_xxxl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxxl_ghahvei_kotah = tedad_palto_zanane_xxxl_ghahvei_kotah * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxxl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxxl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xxxl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xxxl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxxl_ghahvei_boland = tedad_palto_zanane_xxxl_ghahvei_boland * 9600000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxxl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_zanane_xxxl_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xxxl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_zanane_xxxl_meshki = input("1.kotah 9.000.000    2.boland 9.700.000  3.exit")
                                        
                                        match model_palto_zanane_xxxl_meshki :
                                            case "1":
                                        
                                                tedad_palto_zanane_xxxl_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxxl_meshki_kotah = tedad_palto_zanane_xxxl_meshki_kotah * 9000000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxxl_meshki_kotah_saf = ceil(mablagh_tedad_palto_zanane_xxxl_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_zanane_xxxl_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_zanane_xxxl_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_zanane_xxxl_meshki_boland = tedad_palto_zanane_xxxl_meshki_boland * 9700000 * 1.1
                                        
                                                mablagh_tedad_palto_zanane_xxxl_meshki_boland_saf = ceil(mablagh_tedad_palto_zanane_xxxl_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_zanane_xxxl_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

                    case "2":
                        
                        menu_palto_mardane = input("1.xs  2.s  3.m  4.l  5.xl  6.xxl  7.xxxl 8.exit:")
                        
                        match menu_palto_mardane:
                            case "1":
                        
                                rang_palto_mardane_xs = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                        
                                match rang_palto_mardane_xs:
                                    case "1":
                        
                                        model_palto_mardane_xs_sabz = input("1.kotah 8.000.000    2.boland 8.500.000  3.exit")
                        
                                        match model_palto_mardane_xs_sabz:
                                            case "1":
                        
                                                tedad_palto_mardane_xs_sabz_kotah = int(input("chand ta mikhay?"))
                        
                                                mablagh_tedad_palto_mardane_xs_sabz_kotah = tedad_palto_mardane_xs_sabz_kotah * 8000000 * 1.1
                        
                                                mablagh_tedad_palto_mardane_xs_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_xs_sabz_kotah)
                        
                                                print(mablagh_tedad_palto_mardane_xs_sabz_kotah_saf)
                                                break
                        
                                            case "2":
                        
                                                tedad_palto_mardane_xs_sabz_boland = int(input("chand ta mikhay?"))
                        
                                                mablagh_tedad_palto_mardane_xs_sabz_boland = tedad_palto_mardane_xs_sabz_boland * 8500000 * 1.1
                        
                                                mablagh_tedad_palto_mardane_xs_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_xs_sabz_boland)
                        
                                                print(mablagh_tedad_palto_mardane_xs_sabz_boland_saf)
                                                break
                        
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_xs_ghahvei = input("1.kotah 8.100.000    2.boland 8.600.000  3.exit")
                                        
                                        match model_palto_mardane_xs_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_xs_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xs_ghahvei_kotah = tedad_palto_mardane_xs_ghahvei_kotah * 8100000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xs_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_xs_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xs_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xs_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xs_ghahvei_boland = tedad_palto_mardane_xs_ghahvei_boland * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xs_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_xs_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xs_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_xs_meshki = input("1.kotah 8.200.000    2.boland 8.700.000  3.exit")
                                        
                                        match model_palto_mardane_xs_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_xs_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xs_meshki_kotah = tedad_palto_mardane_xs_meshki_kotah * 8200000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xs_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_xs_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xs_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xs_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xs_meshki_boland = tedad_palto_mardane_xs_meshki_boland * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xs_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_xs_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xs_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                            case "2":
                                
                                rang_palto_mardane_s = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_s:
                                    case "1":
                                
                                        model_palto_mardane_s_sabz = input("1.kotah 8.300.000    2.boland 8.800.000  3.exit")
                                
                                        match model_palto_mardane_s_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_s_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_s_sabz_kotah = tedad_palto_mardane_s_sabz_kotah * 8300000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_s_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_s_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_s_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_s_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_s_sabz_boland = tedad_palto_mardane_s_sabz_boland * 8800000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_s_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_s_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_s_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break        
                                
                                    case "2":

                                        model_palto_mardane_s_ghahvei = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                        
                                        match model_palto_mardane_s_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_s_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_s_ghahvei_kotah = tedad_palto_mardane_s_ghahvei_kotah * 8400000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_s_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_s_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_s_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_s_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_s_ghahvei_boland = tedad_palto_mardane_s_ghahvei_boland * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_s_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_s_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_s_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break 

                                    case "3":

                                        model_palto_mardane_s_meshki = input("1.kotah 8.500.000    2.boland 9.000.000  3.exit")
                                        
                                        match model_palto_mardane_s_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_s_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_s_meshki_kotah = tedad_palto_mardane_s_meshki_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_s_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_s_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_s_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_s_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_s_meshki_boland = tedad_palto_mardane_s_meshki_boland * 9000000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_s_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_s_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_s_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break 

                                    case "4":
                                        break        
                                        
                            case "3":

                                rang_palto_mardane_m = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_m:
                                    case "1":
                                
                                        model_palto_mardane_m_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_mardane_m_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_m_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_m_sabz_kotah = tedad_palto_mardane_m_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_m_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_m_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_m_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_m_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_m_sabz_boland = tedad_palto_mardane_m_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_m_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_m_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_m_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_m_ghahvei = input("1.kotah 8.500.000    2.boland 9.200.000  3.exit")
                                        
                                        match model_palto_mardane_m_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_m_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_m_ghahvei_kotah = tedad_palto_mardane_m_ghahvei_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_m_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_m_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_m_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_m_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_m_ghahvei_boland = tedad_palto_mardane_m_ghahvei_boland * 9200000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_m_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_m_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_m_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_m_meshki = input("1.kotah 8.700.000    2.boland 9.400.000  3.exit")
                                        
                                        match model_palto_mardane_m_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_m_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_m_meshki_kotah = tedad_palto_mardane_m_meshki_kotah * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_m_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_m_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_m_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_m_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_m_meshki_boland = tedad_palto_mardane_m_meshki_boland * 9400000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_m_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_m_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_m_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break
                                
                            case "4":

                                rang_palto_mardane_l = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_l:
                                    case "1":
                                
                                        model_palto_mardane_l_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_mardane_l_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_l_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_l_sabz_kotah = tedad_palto_mardane_l_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_l_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_l_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_l_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_l_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_l_sabz_boland = tedad_palto_mardane_l_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_l_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_l_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_l_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_l_ghahvei = input("1.kotah 8.600.000    2.boland 9.400.000  3.exit")
                                        
                                        match model_palto_mardane_l_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_l_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_l_ghahvei_kotah = tedad_palto_mardane_l_ghahvei_kotah * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_l_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_l_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_l_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_l_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_l_ghahvei_boland = tedad_palto_mardane_l_ghahvei_boland * 9400000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_l_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_l_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_l_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_l_meshki = input("1.kotah 8.900.000    2.boland 9.700.000  3.exit")
                                        
                                        match model_palto_mardane_l_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_l_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_l_meshki_kotah = tedad_palto_mardane_l_meshki_kotah * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_l_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_l_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_l_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_l_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_l_meshki_boland = tedad_palto_mardane_l_meshki_boland * 9700000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_l_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_l_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_l_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

                            case "5":

                                rang_palto_mardane_xl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_xl:
                                    case "1":
                                
                                        model_palto_mardane_xl_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_mardane_xl_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_xl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xl_sabz_kotah = tedad_palto_mardane_xl_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xl_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_xl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_xl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_xl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xl_sabz_boland = tedad_palto_mardane_xl_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xl_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_xl_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_xl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_xl_ghahvei = input("1.kotah 8.600.000    2.boland 9.100.000  3.exit")
                                        
                                        match model_palto_mardane_xl_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_xl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xl_ghahvei_kotah = tedad_palto_mardane_xl_ghahvei_kotah * 8600000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_xl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xl_ghahvei_boland = tedad_palto_mardane_xl_ghahvei_boland * 9100000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_xl_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_xl_meshki = input("1.kotah 8.800.000    2.boland 9.300.000  3.exit")
                                        
                                        match model_palto_mardane_xl_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_xl_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xl_meshki_kotah = tedad_palto_mardane_xl_meshki_kotah * 8800000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xl_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_xl_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xl_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xl_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xl_meshki_boland = tedad_palto_mardane_xl_meshki_boland * 9300000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xl_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_xl_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xl_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

                            case "6":

                                rang_palto_mardane_xxl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_xxl:
                                    case "1":
                                
                                        model_palto_mardane_xxl_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_mardane_xxl_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_xxl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xxl_sabz_kotah = tedad_palto_mardane_xxl_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xxl_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_xxl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_xxl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xxl_sabz_boland = tedad_palto_mardane_xxl_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xxl_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_xxl_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_xxl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_xxl_ghahvei = input("1.kotah 8.500.000    2.boland 9.300.000  3.exit")
                                        
                                        match model_palto_mardane_xxl_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_xxl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxl_ghahvei_kotah = tedad_palto_mardane_xxl_ghahvei_kotah * 8500000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xxl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xxl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxl_ghahvei_boland = tedad_palto_mardane_xxl_ghahvei_boland * 9300000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_xxl_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xxl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_xxl_mashki = input("1.kotah 8.700.000    2.boland 9.500.000  3.exit")
                                        
                                        match model_palto_mardane_xxl_mashki:
                                            case "1":
                                        
                                                tedad_palto_mardane_xxl_mashki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxl_mashki_kotah = tedad_palto_mardane_xxl_mashki_kotah * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxl_mashki_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxl_mashki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xxl_mashki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xxl_mashki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxl_mashki_boland = tedad_palto_mardane_xxl_mashki_boland * 9500000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxl_mashki_boland_saf = ceil(mablagh_tedad_palto_mardane_xxl_mashki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xxl_mashki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

                            case "7":

                                rang_palto_mardane_xxxl = input("1.sabz  2.ghhvei  3.meshki  4.exit")
                                
                                match rang_palto_mardane_xxxl:
                                    case "1":
                                
                                        model_palto_mardane_xxxl_sabz = input("1.kotah 8.400.000    2.boland 8.900.000  3.exit")
                                
                                        match model_palto_mardane_xxxl_sabz:
                                            case "1":
                                
                                                tedad_palto_mardane_xxxl_sabz_kotah = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xxxl_sabz_kotah = tedad_palto_mardane_xxxl_sabz_kotah * 8400000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xxxl_sabz_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxxl_sabz_kotah)
                                
                                                print(mablagh_tedad_palto_mardane_xxxl_sabz_kotah_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_palto_mardane_xxxl_sabz_boland = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_palto_mardane_xxxl_sabz_boland = tedad_palto_mardane_xxxl_sabz_boland * 8900000 * 1.1
                                
                                                mablagh_tedad_palto_mardane_xxxl_sabz_boland_saf = ceil(mablagh_tedad_palto_mardane_xxxl_sabz_boland)
                                
                                                print(mablagh_tedad_palto_mardane_xxxl_sabz_boland_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_palto_mardane_xxxl_ghahvei = input("1.kotah 8.700.000    2.boland 9.400.000  3.exit")
                                        
                                        match model_palto_mardane_xxxl_ghahvei:
                                            case "1":
                                        
                                                tedad_palto_mardane_xxxl_ghahvei_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxxl_ghahvei_kotah = tedad_palto_mardane_xxxl_ghahvei_kotah * 8700000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxxl_ghahvei_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxxl_ghahvei_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xxxl_ghahvei_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xxxl_ghahvei_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxxl_ghahvei_boland = tedad_palto_mardane_xxxl_ghahvei_boland * 9400000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxxl_ghahvei_boland_saf = ceil(mablagh_tedad_palto_mardane_xxxl_ghahvei_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xxxl_ghahvei_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_palto_mardane_xxxl_meshki = input("1.kotah 8.900.000    2.boland 9.600.000  3.exit")
                                        
                                        match model_palto_mardane_xxxl_meshki:
                                            case "1":
                                        
                                                tedad_palto_mardane_xxxl_meshki_kotah = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxxl_meshki_kotah = tedad_palto_mardane_xxxl_meshki_kotah * 8900000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxxl_meshki_kotah_saf = ceil(mablagh_tedad_palto_mardane_xxxl_meshki_kotah)
                                        
                                                print(mablagh_tedad_palto_mardane_xxxl_meshki_kotah_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_palto_mardane_xxxl_meshki_boland = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_palto_mardane_xxxl_meshki_boland = tedad_palto_mardane_xxxl_meshki_boland * 9600000 * 1.1
                                        
                                                mablagh_tedad_palto_mardane_xxxl_meshki_boland_saf = ceil(mablagh_tedad_palto_mardane_xxxl_meshki_boland)
                                        
                                                print(mablagh_tedad_palto_mardane_xxxl_meshki_boland_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":
                                        break

            case "3":

                menu_shalvar = input("1.zanane 2.mardane")

                match menu_shalvar:
                    case "1":

                        menu_shalvar_zanane = input("1.jin   2.katan  3.exit")

                        match menu_shalvar_zanane:
                            case "1":

                                size_menu_shalvar_zanane_jin = input("1.34   2.36   3.38   4.40   5.42   6.exit")

                                match size_menu_shalvar_zanane_jin:
                                    case "1":

                                        model_shalvar_zanae_jin_34 = input("1.skini 2.000.000  2.slim 2.300.000  3.exit")

                                        match model_shalvar_zanae_jin_34:
                                            case "1":

                                                tedad_model_shalvar_zanae_jin_34 = int(input("chand ta mikhay?"))

                                                mablagh_tedad_model_shalvar_zanae_jin_34 = tedad_model_shalvar_zanae_jin_34 * 2000000 * 1.1

                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_34)

                                                print (mablagh_saf)
                                                break

                                            case "2":

                                                tedad_model_shalvar_zanae_jin_34 = int(input("chand ta mikhay?"))
                                                
                                                mablagh_tedad_model_shalvar_zanae_jin_34 = tedad_model_shalvar_zanae_jin_34 * 2300000 * 1.1
                                                
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_34)
                                                
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "2":

                                        model_shalvar_zanae_jin_36 = input("1.skini 2.200.000  2.slim 2.500.000  3.exit")
                                        
                                        match model_shalvar_zanae_jin_36:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_jin_36 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_36 = tedad_model_shalvar_zanae_jin_36 * 2200000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_36)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_jin_36 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_36 = tedad_model_shalvar_zanae_jin_36 * 2500000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_36)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "3":

                                        model_shalvar_zanae_jin_38 = input("1.skini 2.400.000  2.slim 2.600.000  3.exit")
                                        
                                        match model_shalvar_zanae_jin_38:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_jin_38 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_38 = tedad_model_shalvar_zanae_jin_38 * 2400000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_38)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_jin_38 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_38 = tedad_model_shalvar_zanae_jin_38 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_38)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "4":

                                        model_shalvar_zanae_jin_40 = input("1.skini 2.600.000  2.slim 2.800.000  3.exit")
                                        
                                        match model_shalvar_zanae_jin_40:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_jin_40 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_40 = tedad_model_shalvar_zanae_jin_40 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_40)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_jin_40 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_40 = tedad_model_shalvar_zanae_jin_40 * 2800000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_40)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "5":

                                        model_shalvar_zanae_jin_42 = input("1.skini 2.800.000  2.slim 3.000.000  3.exit")
                                        
                                        match model_shalvar_zanae_jin_42:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_jin_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_42 = tedad_model_shalvar_zanae_jin_42 * 2800000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_jin_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_jin_42 = tedad_model_shalvar_zanae_jin_42 * 3000000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_jin_42)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "6":

                                        break

                            
                            
                            
                            case "2":

                                size_menu_shalvar_zanane_katan = input("1.34   2.36   3.38   4.40   5.42   6.exit")
                                
                                match size_menu_shalvar_zanane_katan:
                                    case "1":
                                
                                        model_shalvar_zanae_katan_34 = input("1.skini 2.000.000  2.slim 2.300.000  3.exit")
                                
                                        match model_shalvar_zanae_katan_34:
                                            case "1":
                                
                                                tedad_model_shalvar_zanae_katan_34 = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_model_shalvar_zanae_katan_34 = tedad_model_shalvar_zanae_katan_34 * 2000000 * 1.1
                                
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_34)
                                
                                                print (mablagh_saf)
                                                break
                                            
                                
                                            case "2":
                                
                                                tedad_model_shalvar_zanae_katan_34 = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_model_shalvar_zanae_katan_34 = tedad_model_shalvar_zanae_katan_34 * 2300000 * 1.1
                                
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_34)
                                
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "2":

                                        model_shalvar_zanae_katan_36 = input("1.skini 2.200.000  2.slim 2.500.000  3.exit")
                                        
                                        match model_shalvar_zanae_katan_36:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_katan_36 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_36 = tedad_model_shalvar_zanae_katan_36 * 2200000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_36)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_katan_36 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_36 = tedad_model_shalvar_zanae_katan_36 * 2500000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_36)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "3":

                                        model_shalvar_zanae_katan_38 = input("1.skini 2.400.000  2.slim 2.600.000  3.exit")
                                        
                                        match model_shalvar_zanae_katan_38:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_katan_38 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_38 = tedad_model_shalvar_zanae_katan_38 * 2400000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_38)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_katan_38 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_38 = tedad_model_shalvar_zanae_katan_38 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_38)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "4":

                                        model_shalvar_zanae_katan_40 = input("1.skini 2.600.000  2.slim 2.800.000  3.exit")
                                        
                                        match model_shalvar_zanae_katan_40:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_katan_40 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_40 = tedad_model_shalvar_zanae_katan_40 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_40)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_katan_40 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_40 = tedad_model_shalvar_zanae_katan_40 * 2800000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_40)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "5":

                                        model_shalvar_zanae_katan_42 = input("1.skini 2.800.000  2.slim 3.000.000  3.exit")
                                        
                                        match model_shalvar_zanae_katan_42:
                                            case "1":
                                        
                                                tedad_model_shalvar_zanae_katan_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_42 = tedad_model_shalvar_zanae_katan_42 * 2800000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_zanae_katan_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_zanae_katan_42 = tedad_model_shalvar_zanae_katan_42 * 3000000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_zanae_katan_42)
                                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "6":

                                        break

                            case "3":
                                break

                    case "2":
                        
                        menu_shalvar_mardane = input("1.jin   2.katan  3.exit")
                        
                        match menu_shalvar_mardane:
                            case "1":
                        
                                size_menu_shalvar_mardane_jin = input("1.40   2.42   3.44   4.46   5.48   6.exit")
                        
                                match size_menu_shalvar_mardane_jin:
                                    case "1":
                        
                                        model_shalvar_mardane_jin_40 = input("1.skini 2.000.000  2.slim 2.300.000  3.exit")
                        
                                        match model_shalvar_mardane_jin_40:
                                            case "1":
                        
                                                tedad_model_shalvar_mardane_jin_40 = int(input("chand ta mikhay?"))
                        
                                                mablagh_tedad_model_shalvar_mardane_jin_40 = tedad_model_shalvar_mardane_jin_40 * 2000000 * 1.1
                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_40)
                        
                                                print (mablagh_saf)
                                                break
                        
                                            case "2":
                        
                                                tedad_model_shalvar_mardane_jin_40 = int(input("chand ta mikhay?"))
                        
                                                mablagh_tedad_model_shalvar_mardane_jin_40 = tedad_model_shalvar_mardane_jin_40 * 2300000 * 1.1
                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_40)
                        
                                                print (mablagh_saf)
                                                break

                                            case "3":
                                                break

                                    case "2":

                                        model_shalvar_mardane_jin_42 = input("1.skini 2.200.000  2.slim 2.500.000  3.exit")
                                        
                                        match model_shalvar_mardane_jin_42:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_jin_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_42 = tedad_model_shalvar_mardane_jin_42 * 2200000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_jin_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_42 = tedad_model_shalvar_mardane_jin_42 * 2500000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_shalvar_mardane_jin_44 = input("1.skini 2.400.000  2.slim 2.700.000  3.exit")
                                        
                                        match model_shalvar_mardane_jin_44:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_jin_44 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_44 = tedad_model_shalvar_mardane_jin_44 * 2400000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_44)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_jin_44 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_44 = tedad_model_shalvar_mardane_jin_44 * 2700000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_44)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":

                                        model_shalvar_mardane_jin_46 = input("1.skini 2.600.000  2.slim 2.900.000  3.exit")
                                        
                                        match model_shalvar_mardane_jin_46:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_jin_46 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_46 = tedad_model_shalvar_mardane_jin_46 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_46)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_jin_46 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_46 = tedad_model_shalvar_mardane_jin_46 * 2900000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_46)
                                        
                                                print (mablagh_saf)
                                                break

                                    case "5":

                                        model_shalvar_mardane_jin_48 = input("1.skini 2.800.000  2.slim 3.100.000  3.exit")
                                        
                                        match model_shalvar_mardane_jin_48:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_jin_48 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_48 = tedad_model_shalvar_mardane_jin_48 * 2800000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_48)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_jin_48 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_jin_48 = tedad_model_shalvar_mardane_jin_48 * 3100000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_jin_48)
                                        
                                                print (mablagh_saf)
                                                break

                                    case "6":
                                        break

                            case "2":
                                
                                size_menu_shalvar_mardane_katan = input("1.40   2.42   3.44   4.46   5.48   6.exit")
                                
                                match size_menu_shalvar_mardane_katan:
                                    case "1":
                                
                                        model_shalvar_mardane_katan_40 = input("1.skini 2.000.000  2.slim 2.300.000  3.exit")
                                
                                        match model_shalvar_mardane_katan_40:
                                            case "1":
                                
                                                tedad_model_shalvar_mardane_katan_40 = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_model_shalvar_mardane_katan_40 = tedad_model_shalvar_mardane_katan_40 * 2000000 * 1.1
                                
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_40)
                                
                                                print (mablagh_saf)
                                                break
                                
                                            case "2":
                                
                                                tedad_model_shalvar_mardane_katan_40 = int(input("chand ta mikhay?"))
                                
                                                mablagh_tedad_model_shalvar_mardane_katan_40 = tedad_model_shalvar_mardane_katan_40 * 2300000 * 1.1
                                
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_40)
                                
                                                print (mablagh_saf)
                                                break
                                
                                            case "3":
                                                break

                                    case "2":

                                        model_shalvar_mardane_katan_42 = input("1.skini 2.200.000  2.slim 2.400.000  3.exit")
                                        
                                        match model_shalvar_mardane_katan_42:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_katan_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_42 = tedad_model_shalvar_mardane_katan_42 * 2200000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_katan_42 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_42 = tedad_model_shalvar_mardane_katan_42 * 2400000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_42)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "3":

                                        model_shalvar_mardane_katan_44 = input("1.skini 2.400.000  2.slim 2.500.000  3.exit")
                                        
                                        match model_shalvar_mardane_katan_44:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_katan_44 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_44 = tedad_model_shalvar_mardane_katan_44 * 2400000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_44)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_katan_44 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_44 = tedad_model_shalvar_mardane_katan_44 * 2500000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_44)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "4":

                                        model_shalvar_mardane_katan_46 = input("1.skini 2.500.000  2.slim 2.600.000  3.exit")
                                        
                                        match model_shalvar_mardane_katan_46:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_katan_46 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_46 = tedad_model_shalvar_mardane_katan_46 * 2500000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_46)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_katan_46 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_46 = tedad_model_shalvar_mardane_katan_46 * 2600000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_46)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "5":

                                        model_shalvar_mardane_katan_48 = input("1.skini 2.700.000  2.slim 2.900.000  3.exit")
                                        
                                        match model_shalvar_mardane_katan_48:
                                            case "1":
                                        
                                                tedad_model_shalvar_mardane_katan_48 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_48 = tedad_model_shalvar_mardane_katan_48 * 2700000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_48)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "2":
                                        
                                                tedad_model_shalvar_mardane_katan_48 = int(input("chand ta mikhay?"))
                                        
                                                mablagh_tedad_model_shalvar_mardane_katan_48 = tedad_model_shalvar_mardane_katan_48 * 2900000 * 1.1
                                        
                                                mablagh_saf = ceil(mablagh_tedad_model_shalvar_mardane_katan_48)
                                        
                                                print (mablagh_saf)
                                                break
                                        
                                            case "3":
                                                break

                                    case "6":

                                        break        

                            case "3":
                                break

            case "4":

                menu_kolah = input("1.mardane  2.zanane  3.exit")

                match menu_kolah:
                    case "1":

                        menu_kolah_mardane = input("1.beisbali  2.zemestone  3.exit")

                        match menu_kolah_mardane:
                            case "1":

                                rang_kolah_mardane_beisbali = input("1.meshki 1.200.000  2.sefid 1.270.000  3.sabz 1.300.000  4.exit")

                                match rang_kolah_mardane_beisbali:
                                    case "1":

                                        tedad_kolah_mardane_beisbali = int(input("chand ta mikhay?"))

                                        mablagh_tedad_kolah_mardane_beisbali = tedad_kolah_mardane_beisbali * 1200000 * 1.1

                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_beisbali)

                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_kolah_mardane_beisbali = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_kolah_mardane_beisbali = tedad_kolah_mardane_beisbali * 1270000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_beisbali)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_kolah_mardane_beisbali = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_kolah_mardane_beisbali = tedad_kolah_mardane_beisbali * 1300000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_beisbali)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":
                                        break

                            case "2":

                                rang_kolah_mardane_zemeston = input("1.meshki 1.500.000  2.sefid 1.530.000  3.sabz 1.800.000  4.ghahvei 2.000.000  5.exit")
                                
                                match rang_kolah_mardane_zemeston:
                                    case "1":
                                
                                        tedad_kolah_mardane_zemeston = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_kolah_mardane_zemeston = tedad_kolah_mardane_zemeston * 1500000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_zemeston)
                                
                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_kolah_mardane_zemeston = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_kolah_mardane_zemeston = tedad_kolah_mardane_zemeston * 1530000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_zemeston)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_kolah_mardane_zemeston = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_kolah_mardane_zemeston = tedad_kolah_mardane_zemeston * 1800000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_zemeston)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":

                                        tedad_kolah_mardane_zemeston = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_kolah_mardane_zemeston = tedad_kolah_mardane_zemeston * 2000000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_kolah_mardane_zemeston)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "5":
                                        break

                            case "3":
                                break

                    case "2":

                        menu_kolah_zanane = input("1.baket  2.zemestone  3.exit")

                        match menu_kolah_zanane:
                            case "1":

                                rang_kolah_zanane_baket = input("1.sefid 2.000.000   2.sormeei 2.100.000   3.kerem 2.200.000   4.exit")

                                match rang_kolah_zanane_baket:
                                    case "1":

                                        tedad_kolah_zanane_baket = int(input("chand ta mikhay?"))

                                        mablagh_kolah_zanane_baket = tedad_kolah_zanane_baket * 2000000 * 1.1

                                        mablagh_saf = ceil(mablagh_kolah_zanane_baket)

                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_kolah_zanane_baket = int(input("chand ta mikhay?"))
                                        
                                        mablagh_kolah_zanane_baket = tedad_kolah_zanane_baket * 2100000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_kolah_zanane_baket)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_kolah_zanane_baket = int(input("chand ta mikhay?"))
                                        
                                        mablagh_kolah_zanane_baket = tedad_kolah_zanane_baket * 2200000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_kolah_zanane_baket)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":
                                        break

                            case "2":

                                rang_kolah_zanane_zemeston = input("1.sefid 2.400.000   2.sormeei 2.600.000   3.meshki 2.900.000   4.exit")
                                
                                match rang_kolah_zanane_zemeston :
                                    case "1":
                                
                                        tedad_kolah_zanane_zemeston  = int(input("chand ta mikhay?"))
                                
                                        mablagh_kolah_zanane_zemeston  = tedad_kolah_zanane_zemeston  * 2400000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_kolah_zanane_zemeston )
                                
                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_kolah_zanane_zemeston  = int(input("chand ta mikhay?"))
                                        
                                        mablagh_kolah_zanane_zemeston  = tedad_kolah_zanane_zemeston  * 2600000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_kolah_zanane_zemeston )
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_kolah_zanane_zemeston  = int(input("chand ta mikhay?"))
                                        
                                        mablagh_kolah_zanane_zemeston  = tedad_kolah_zanane_zemeston  * 2900000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_kolah_zanane_zemeston )
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":
                                        break

                    case "3":
                        break                        
                                        
            case "5":

                menu_hodi = input("1.zanane  2.mardane  3.exit:")

                match menu_hodi:
                    case "1":

                        rang_hodi_zanane = input("1.sefid  2.zard  3.meshki  4.sorati  5.sabz  6.exit:")

                        match rang_hodi_zanane:
                            case "1":

                                size_hodi_zanane = input("1.xs  3.000.000   2.s 3.100.000   3.m 3.200.000   4.l 3.300.000   5.xl 3.400.000   6.xxl 3.500.000  7.xxxl 3.600.000  8.exit")

                                match size_hodi_zanane:
                                    case "1":

                                        tedad_hodi_zanane_xs = int(input("chand ta mikhay?"))

                                        mablagh_tedad_hodi_zanane_xs = tedad_hodi_zanane_xs * 3000000 * 1.1

                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xs)

                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_hodi_zanane_s = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_s = tedad_hodi_zanane_s* 3100000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_s)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_hodi_zanane_m = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_m = tedad_hodi_zanane_m * 3200000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_m)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":

                                        tedad_hodi_zanane_l = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_l = tedad_hodi_zanane_l * 3300000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_l)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "5":

                                        tedad_hodi_zanane_xl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xl = tedad_hodi_zanane_xl * 3400000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "6":

                                        tedad_hodi_zanane_xxl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xxl = tedad_hodi_zanane_xxl * 3500000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "7":

                                        tedad_hodi_zanane_xxxl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xxxl = tedad_hodi_zanane_xxxl * 3100000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxxl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "8":
                                        break

                            case "2":

                                size_hodi_zanane = input("1.xs  3.100.000   2.s 3.200.000   3.m 3.300.000   4.l 3.400.000   5.xl 3.500.000   6.xxl 3.560.000  7.xxxl 3.700.000  8.exit")
                                
                                match size_hodi_zanane:
                                    case "1":
                                
                                        tedad_hodi_zanane_xs = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xs = tedad_hodi_zanane_xs * 3100000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xs)
                                
                                        print(mablagh_saf)
                                        break

                                    case "2":

                                        tedad_hodi_zanane_s = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_s = tedad_hodi_zanane_s * 3200000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_s)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "3":

                                        tedad_hodi_zanane_m = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_m = tedad_hodi_zanane_m * 3300000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_m)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "4":

                                        tedad_hodi_zanane_l = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_l = tedad_hodi_zanane_l * 3400000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_l)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "5":

                                        tedad_hodi_zanane_xl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xl = tedad_hodi_zanane_xl * 3500000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "6":

                                        tedad_hodi_zanane_xxl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xxl = tedad_hodi_zanane_xxl * 3600000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "7":

                                        tedad_hodi_zanane_xxxl = int(input("chand ta mikhay?"))
                                        
                                        mablagh_tedad_hodi_zanane_xxxl = tedad_hodi_zanane_xxxl * 3700000 * 1.1
                                        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxxl)
                                        
                                        print(mablagh_saf)
                                        break

                                    case "8":
                                        break

                            case "3":

                                size_hodi_zanane = input("1.xs  3.200.000   2.s 3.300.000   3.m 3.400.000   4.l 3.400.000   5.xl 3.500.000   6.xxl 3.600.000  7.xxxl 3.800.000  8.exit")
                                
                                match size_hodi_zanane:
                                    case "1":
                                
                                        tedad_hodi_zanane_xs = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xs = tedad_hodi_zanane_xs * 3200000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xs)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "2":
                                
                                        tedad_hodi_zanane_s = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_s = tedad_hodi_zanane_s * 3300000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_s)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "3":
                                
                                        tedad_hodi_zanane_m = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_m = tedad_hodi_zanane_m * 3400000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_m)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "4":
                                
                                        tedad_hodi_zanane_l = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_l = tedad_hodi_zanane_l * 3500000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_l)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "5":
                                
                                        tedad_hodi_zanane_xl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xl = tedad_hodi_zanane_xl * 3600000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "6":
                                
                                        tedad_hodi_zanane_xxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxl = tedad_hodi_zanane_xxl * 3700000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "7":
                                
                                        tedad_hodi_zanane_xxxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxxl = tedad_hodi_zanane_xxxl * 3800000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "8":
                                        break

                            case "4":

                                size_hodi_zanane = input("1.xs  3.300.000   2.s 3.400.000   3.m 3.500.000   4.l 3.600.000   5.xl 3.700.000   6.xxl 3.800.000  7.xxxl 3.900.000  8.exit")
                                
                                match size_hodi_zanane:
                                    case "1":
                                
                                        tedad_hodi_zanane_xs = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xs = tedad_hodi_zanane_xs * 3300000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xs)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "2":
                                
                                        tedad_hodi_zanane_s = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_s = tedad_hodi_zanane_s * 3400000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_s)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "3":
                                
                                        tedad_hodi_zanane_m = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_m = tedad_hodi_zanane_m * 3500000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_m)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "4":
                                
                                        tedad_hodi_zanane_l = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_l = tedad_hodi_zanane_l * 3600000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_l)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "5":
                                
                                        tedad_hodi_zanane_xl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xl = tedad_hodi_zanane_xl * 3700000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "6":
                                
                                        tedad_hodi_zanane_xxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxl = tedad_hodi_zanane_xxl * 3800000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "7":
                                
                                        tedad_hodi_zanane_xxxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxxl = tedad_hodi_zanane_xxxl * 3900000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "8":
                                        break

                            case "5":
                                
                                size_hodi_zanane = input("1.xs  3.400.000   2.s 3.500.000   3.m 3.600.000   4.l 3.700.000   5.xl 3.800.000   6.xxl 3.900.000  7.xxxl 4.000.000  8.exit")
                                
                                match size_hodi_zanane:
                                    case "1":
                                
                                        tedad_hodi_zanane_xs = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xs = tedad_hodi_zanane_xs * 3400000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xs)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "2":
                                
                                        tedad_hodi_zanane_s = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_s = tedad_hodi_zanane_s * 3500000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_s)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "3":
                                
                                        tedad_hodi_zanane_m = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_m = tedad_hodi_zanane_m * 3600000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_m)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "4":
                                
                                        tedad_hodi_zanane_l = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_l = tedad_hodi_zanane_l * 3700000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_l)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "5":
                                
                                        tedad_hodi_zanane_xl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xl = tedad_hodi_zanane_xl * 3800000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "6":
                                
                                        tedad_hodi_zanane_xxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxl = tedad_hodi_zanane_xxl * 3900000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "7":
                                
                                        tedad_hodi_zanane_xxxl = int(input("chand ta mikhay?"))
                                
                                        mablagh_tedad_hodi_zanane_xxxl = tedad_hodi_zanane_xxxl * 4000000 * 1.1
                                
                                        mablagh_saf = ceil(mablagh_tedad_hodi_zanane_xxxl)
                                
                                        print(mablagh_saf)
                                        break
                                
                                    case "8":
                                        break

                            case "6":
                                break

                            
                    case "2":
        
                        rang_hodi_mardane = input("1.sefid  2.zard  3.meshki  4.sorati  5.sabz  6.exit:")
        
                        match rang_hodi_mardane:
                            case "1":
        
                                size_hodi_mardane = input("1.xs  3.000.000   2.s 3.100.000   3.m 3.200.000   4.l 3.300.000   5.xl 3.400.000   6.xxl 3.500.000  7.xxxl 3.600.000  8.exit")
        
                                match size_hodi_mardane:
                                    case "1":
        
                                        tedad_hodi_mardane_xs = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xs = tedad_hodi_mardane_xs * 3000000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xs)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "2":
        
                                        tedad_hodi_mardane_s = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_s = tedad_hodi_mardane_s* 3100000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_s)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "3":
        
                                        tedad_hodi_mardane_m = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_m = tedad_hodi_mardane_m * 3200000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_m)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "4":
        
                                        tedad_hodi_mardane_l = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_l = tedad_hodi_mardane_l * 3300000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_l)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "5":
        
                                        tedad_hodi_mardane_xl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xl = tedad_hodi_mardane_xl * 3400000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "6":
        
                                        tedad_hodi_mardane_xxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxl = tedad_hodi_mardane_xxl * 3500000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "7":
        
                                        tedad_hodi_mardane_xxxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxxl = tedad_hodi_mardane_xxxl * 3100000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "8":
                                        break
        
                            case "2":
        
                                size_hodi_mardane = input("1.xs  3.100.000   2.s 3.200.000   3.m 3.300.000   4.l 3.400.000   5.xl 3.500.000   6.xxl 3.560.000  7.xxxl 3.700.000  8.exit")
        
                                match size_hodi_zanane:
                                    case "1":
        
                                        tedad_hodi_mardane_xs = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xs = tedad_hodi_mardane_xs * 3100000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xs)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "2":
        
                                        tedad_hodi_mardane_s = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_s = tedad_hodi_mardane_s * 3200000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_s)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "3":
        
                                        tedad_hodi_mardane_m = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_m = tedad_hodi_mardane_m * 3300000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_m)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "4":
        
                                        tedad_hodi_mardane_l = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_l = tedad_hodi_mardane_l * 3400000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_l)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "5":
        
                                        tedad_hodi_mardane_xl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xl = tedad_hodi_mardane_xl * 3500000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "6":
        
                                        tedad_hodi_mardane_xxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxl = tedad_hodi_mardane_xxl * 3600000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "7":
        
                                        tedad_hodi_mardane_xxxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxxl = tedad_hodi_mardane_xxxl * 3700000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "8":
                                        break
        
                            case "3":
        
                                size_hodi_mardane = input("1.xs  3.200.000   2.s 3.300.000   3.m 3.400.000   4.l 3.400.000   5.xl 3.500.000   6.xxl 3.600.000  7.xxxl 3.800.000  8.exit")
        
                                match size_hodi_mardane:
                                    case "1":
        
                                        tedad_hodi_mardane_xs = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xs = tedad_hodi_mardane_xs * 3200000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xs)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "2":
        
                                        tedad_hodi_mardane_s = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_s = tedad_hodi_mardane_s * 3300000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_s)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "3":
        
                                        tedad_hodi_mardane_m = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_m = tedad_hodi_mardane_m * 3400000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_m)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "4":
        
                                        tedad_hodi_mardane_l = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_l = tedad_hodi_mardane_l * 3500000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_l)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "5":
        
                                        tedad_hodi_mardane_xl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xl = tedad_hodi_mardane_xl * 3600000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "6":
        
                                        tedad_hodi_mardane_xxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxl = tedad_hodi_mardane_xxl * 3700000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "7":
        
                                        tedad_hodi_mardane_xxxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxxl = tedad_hodi_mardane_xxxl * 3800000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "8":
                                        break
        
                            case "4":
        
                                size_hodi_mardane = input("1.xs  3.300.000   2.s 3.400.000   3.m 3.500.000   4.l 3.600.000   5.xl 3.700.000   6.xxl 3.800.000  7.xxxl 3.900.000  8.exit")
        
                                match size_hodi_mardane:
                                    case "1":
        
                                        tedad_hodi_mardane_xs = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xs = tedad_hodi_mardane_xs * 3300000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xs)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "2":
        
                                        tedad_hodi_mardane_s = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_s = tedad_hodi_mardane_s * 3400000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_s)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "3":
        
                                        tedad_hodi_mardane_m = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_m = tedad_hodi_mardane_m * 3500000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_m)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "4":
        
                                        tedad_hodi_mardane_l = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_l = tedad_hodi_mardane_l * 3600000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_l)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "5":
        
                                        tedad_hodi_mardane_xl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xl = tedad_hodi_mardane_xl * 3700000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "6":
        
                                        tedad_hodi_mardane_xxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxl = tedad_hodi_mardane_xxl * 3800000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "7":
        
                                        tedad_hodi_mardane_xxxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxxl = tedad_hodi_mardane_xxxl * 3900000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "8":
                                        break
        
                            case "5":
        
                                size_hodi_mardane = input("1.xs  3.400.000   2.s 3.500.000   3.m 3.600.000   4.l 3.700.000   5.xl 3.800.000   6.xxl 3.900.000  7.xxxl 4.000.000  8.exit")
        
                                match size_hodi_mardane:
                                    case "1":
        
                                        tedad_hodi_mardane_xs = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xs = tedad_hodi_mardane_xs * 3400000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xs)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "2":
        
                                        tedad_hodi_mardane_s = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_s = tedad_hodi_mardane_s * 3500000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_s)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "3":
        
                                        tedad_hodi_mardane_m = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_m = tedad_hodi_mardane_m * 3600000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_m)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "4":
        
                                        tedad_hodi_mardane_l = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_l = tedad_hodi_mardane_l * 3700000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_l)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "5":
        
                                        tedad_hodi_mardane_xl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xl = tedad_hodi_mardane_xl * 3800000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "6":
        
                                        tedad_hodi_mardane_xxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxl = tedad_hodi_mardane_xxl * 3900000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "7":
        
                                        tedad_hodi_mardane_xxxl = int(input("chand ta mikhay?"))
        
                                        mablagh_tedad_hodi_mardane_xxxl = tedad_hodi_mardane_xxxl * 4000000 * 1.1
        
                                        mablagh_saf = ceil(mablagh_tedad_hodi_mardane_xxxl)
        
                                        print(mablagh_saf)
                                        break
        
                                    case "8":
                                        break
        
                            case "6":
                                break               
        
        
                    case "3":
                        break
        
            case "6":

                menu_ertebat  = input("1.shomare tamas   2.addres ma  3.exit")

                match menu_ertebat:
                    case "1":

                        print("09123456789")
                        break

                    case "2":

                        print("khiaban golha _ pasj kharid _ tabaghe aval _ pelak 2")
                        break

                    case "3":
                        break
        
            case "7":
                break
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
                                





                            





                            
                            
                            



                            



                        




                    

                            


                            
                            
                            


        
            





                            
                                    






                                    

                            






            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
                

















                    





                                    







                            


