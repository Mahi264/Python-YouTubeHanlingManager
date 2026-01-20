
import json

def load_data():
    # yha humne try except isliye use kiya ki agr hum file open kre aur woh empty hui toh toh empty list bhejna hai hume 
    try:
        with open('youtube.txt','r') as file:
         return   json.load(file)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    # yha aisa kuch kaam nhi krna tha error aane pr toh try except use nhi kiya
    with open('youtube.txt','w') as file:
        json.dump(videos,file)


def list_all_videos(videos):
   print('\n')
   print('*'*70)
   for index,video in enumerate(videos,start=1):
       print(f"{index}.{video['name']},Duration:{video['Time']}")
   print('\n')
   print('*'*70)    
    

def add_video(videos):
    name=input("Enter a video name:")
    time=input("Enter video time:")
    videos.append({"name":name,"Time":time})
    save_data_helper(videos)


def update_Detail(videos):
    list_all_videos(videos)
    index=int(input("Enter the video number to update"))
    if 1 <= index <=len(videos):
        name=input("Enter the new video name")
        time=input("Enter the new video time")
        videos[index-1]={'name':name,'Time':time}
        save_data_helper(videos)
    else:
        print("Invalid index selected")


def Delete_video(videos):
     list_all_videos(videos)
     index=int(input("Enter the video number to delete"))
     if 1 <= index <=len(videos):
         del videos[index-1]
         print("deletion successful!")
         save_data_helper(videos)
     else:
        print("Invalid index selected")    


# entry point 
def main():
    # videos=[]
    videos=load_data()
    while True:
        print("\n YouTube Manager | choose an option ")
        print("1. List all YouTube videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video Details")
        print("4. Delete a YouTube video")
        print("5. Exit the app")
        choice=input("Enter your choice: ")
        # print(videos)

        match choice:
            case '1':
                list_all_videos(videos)  
            case '2':
                add_video(videos)
            case '3':
                update_Detail(videos)
            case '4':
                Delete_video(videos)
            case '5':
                break
            # handle all other case using _
            case _:
                print("invalid choice")

if __name__=="__main__":
    main()
