"""CLI Python penghitung sisa cuti tahunan karyawan dari jatah, terpakai, dan cuti bersama."""
import argparse
def sisa_cuti(jatah,terpakai,bersama=0):
    return jatah-terpakai-bersama
def main():
    p=argparse.ArgumentParser(description="Hitung sisa cuti"); p.add_argument("jatah",type=int); p.add_argument("terpakai",type=int); p.add_argument("--bersama",type=int,default=0); a=p.parse_args()
    s=sisa_cuti(a.jatah,a.terpakai,a.bersama); print(f"Sisa cuti: {s} hari")
if __name__=="__main__": main()
