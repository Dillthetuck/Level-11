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
    print(f'Current Status: {df.iloc[row_num,8]}\n')

# prompt the user for a new status and update the csv file
# add date validation (Backlog, Playing, Completed, Dropped)
    # new_status = input("Enter a new status (Backlog, Playing, Completed, or Dropped): ")
    # df.at[row_num, "Status"] = new_status
    # print(df.at[row_num, "Status"])

# add a new recommended column if the game meets 2 critera
# Price <= 40 and rating >= 8
    df["Recommended"] = (
    ((df["Rating"] >= 8) & 
     (df["Price"] <= 40))
    .map({True: "Yes", False: "No"})
)

    print(
        df.query("Recommended == 'Yes'")[
            ['Title','Price','Rating','Recommended']
    ].to_string(index=False)
    )





if __name__ == "__main__":
    main()