import requests
def get_random_joke():
    """FETCH A RANDOM JOKE FROM THE OFFICIAL JOKE API"""
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    if response.status_code ==200:
        print(f"\n Full JSON Response:{response.json()}")
        joke_data = response.json()
        return f"{joke_data['setup'] } - {joke_data['punchline']}"
    else:
        return"FAILED TO RETRIEVE JOKE"
def main():
    print("WELCOME TO THE RANDOM JOKE GENERATOR!")
    while True:
        user_input = input("\nPRESS ENTER TO GET A NEW JOKE OR TYPE 'q' / 'exit' TO QUIT: ").strip().lower()
        
        if user_input in ['q', 'exit']:
            print("GOODBYE!")
            break
        else:
            joke = get_random_joke()
            print(f"\n{joke}")
            print(joke)
if __name__ == "__main__":
    main()