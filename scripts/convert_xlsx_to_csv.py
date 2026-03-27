import pandas as pd
import argparse

def convert_xlsx_to_csv(xlsx_file, csv_file):
    # Leggi il file Excel
    df = pd.read_excel(xlsx_file)

    # Scrivi i dati nel file CSV
    df.to_csv(csv_file, index=False)

    print(f'File convertito da {xlsx_file} a {csv_file}')

def main():
    # Crea il parser
    parser = argparse.ArgumentParser(description='Converti file XLSX in CSV')

    # Aggiungi gli argomenti
    parser.add_argument('input', help='Percorso del file XLSX di input')
    parser.add_argument('output', help='Percorso del file CSV di output')

    # Analizza gli argomenti
    args = parser.parse_args()

    # Converti il file
    convert_xlsx_to_csv(args.input, args.output)

if __name__ == '__main__':
    main()
import pandas as pd
import argparse

def convert_xlsx_to_csv(xlsx_file, csv_file):
    # Leggi il file Excel
    df = pd.read_excel(xlsx_file)

    # Scrivi i dati nel file CSV
    df.to_csv(csv_file, index=False)

    print(f'File convertito da {xlsx_file} a {csv_file}')

def main():
    # Crea il parser
    parser = argparse.ArgumentParser(description='Converti file XLSX in CSV')

    # Aggiungi gli argomenti
    parser.add_argument('input', help='Percorso del file XLSX di input')
    parser.add_argument('output', help='Percorso del file CSV di output')

    # Analizza gli argomenti
    args = parser.parse_args()

    # Converti il file
    convert_xlsx_to_csv(args.input, args.output)

if __name__ == '__main__':
    main()

