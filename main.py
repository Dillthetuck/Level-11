import pandas as pd

def main():
    df = pd.read_csv('video_games_raw.csv')

#Input the desired row number
#add data validation (int, in the possible rows)
    while True:
        # row_num = int(input("Enter a row number to inspect: ") )
        row_num = 4
        break
#print all columns on the selected row
    # print(
    #     df.iloc[row_num]
    # )
    print(f"Selected game:\nTitle: {df.iloc[row_num,0]}")
    print(f'Platform: {df.iloc[row_num,1]}')
    print(f'Genre: {df.iloc[row_num,2]}')
    print(f'Rating: {df.iloc[row_num,5]}')
    print(f'Current Status: {df.iloc[row_num,8]}')




if __name__ == "__main__":
    main()