import pandas as pd

def main():
    df = pd.read_csv('video_games_raw.csv')

    print(df.sample(5))
#Input the desired row number
#add data validation (int, in the possible rows)
    while True:
        row_num = int(input("Enter a row number to inspect: ") )
        break
#print all columns on the selected row
    print(
        df.iloc[row_num]
    )
    print(f"Selected game:
          
          
          
          ")

if __name__ == "__main__":
    main()