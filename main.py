import pandas as pd

def main():
    df = pd.read_csv('video_games_raw.csv')

#intro print statement
    print("\nVIDEO GAME CATALOG MANAGER\n")

#Input the desired row number
#add data validation (int, in the possible rows)
    while True:
        try:
            row_num = int(input("Enter a row number to inspect: ") )

            if 0 <= row_num < len(df):
                break
            print("That row doesnt exist")

        except ValueError:
            print("Please enter a wole number")

#print relevant data to the selected row
    print(f"\nSelected game:\nTitle: {df.iloc[row_num,0]}")
    print(f'Platform: {df.iloc[row_num,1]}')
    print(f'Genre: {df.iloc[row_num,2]}')
    print(f'Rating: {df.iloc[row_num,5]}')
    print(f'Current Status: {df.iloc[row_num,8]}\n')

# prompt the user for a new status and update the csv file
# add date validation (Backlog, Playing, Completed, Dropped)
    while True:
        new_status = input("Enter a new status (Backlog, Playing, Completed, or Dropped): ")

        if new_status == "Backlog"or new_status =="Playing" or new_status =="Completed"or new_status =="Dropped":
            df.at[row_num, "Status"] = new_status
            break
        else:
            print("Please enter a valid status\n")


# add a new recommended column if the game meets 2 critera
# Price <= 40 and rating >= 8
    df["Recommended"] = "No"
    
    df.loc[(df["Rating"] >= 8) & (df["Price"] <= 40), "Recommended"] = "Yes"


#print reccomended games list
    print("\nRecommended Games:")
    print(
        df.query("Recommended == 'Yes'")[
            ['Title','Platform', 'Price','Rating']
    ].to_string(index=False)
    )

# Covert the cleaned data to a new csv file
    df.to_csv("video_games_cleaned.csv", index=False)

#prints final message to the user
    print("\nThe catalog has been updated.\nSaved as video_games_cleaned.csv.\n")

if __name__ == "__main__":
    main()