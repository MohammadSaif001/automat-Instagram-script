from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
from pathlib import Path
import os, time
from selenium.webdriver.common.keys import Keys 


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

PROFILE_PATH = os.getenv(
    "PROFILE_PATH",
    os.path.join(Path(__file__).resolve().parent, "insta_profile_data")
)
if not os.path.exists(PROFILE_PATH):
    os.makedirs(PROFILE_PATH, exist_ok=True)
    print("Creating new Chrome profile folder...")

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.page_load_strategy = "eager"

remote_url = os.getenv("SELENIUM_REMOTE_URL")
if remote_url:
    print(f"Using remote Selenium server: {remote_url}")
    print("Running in remote mode: skipping custom Chrome profile path.")
    driver = webdriver.Remote(command_executor=remote_url, options=options)
else:
    options.add_argument(f"user-data-dir={PROFILE_PATH}")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 7)
short_wait = WebDriverWait(driver, 2)

print("Opening Instagram…")
driver.get("https://www.instagram.com/")
reels_xpath = "//a[@href='/reels/']"

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, reels_xpath)))
    print("Existing session found – already logged in.")
except:
    print("Not logged in – please log in manually within 60 seconds.")
    try:
    
        WebDriverWait(driver, 60).until(
            EC.element_to_be_clickable((By.XPATH, reels_xpath))
        )
        print("Logged in successfully.")
    except:
        print("Login not completed. Exiting.")
        driver.quit()
        exit()

for txt in ["Not now", "Not Now"]:
    try:
        
        short_wait.until(EC.element_to_be_clickable((By.XPATH, f"//button[contains(text(), '{txt}')]"))).click()
        print(f"Closed popup: {txt}")
    except:
        pass

print("Opening Reels page…")
driver.get("https://www.instagram.com/reels/")
wait.until(EC.presence_of_element_located((By.TAG_NAME, "video")))

print("Finding <body> element for scrolling...")

body_element = driver.find_element(By.TAG_NAME, "body")

reels_to_watch = 10 #! number of reels will be played

for i in range(reels_to_watch):
    print(f"\nReel #{i+1}")
    active_video = None
    duration = 5.0  # default duration
    
    try:
        # Wait for new video to load
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "video")))
        time.sleep(0.5) #find Video properties 

        videos = driver.find_elements(By.TAG_NAME, "video")
        
        # find the active (playing) video
        for v in videos:
            try:
                playing = driver.execute_script("return !arguments[0].paused;", v)
                if playing:
                    active_video = v
                    break
            except:
                continue 
        if not active_video and videos:
            active_video = videos[0]
            print("No playing video found, selecting first available video.")

        #if video found, get its duration
        if active_video:
            vid_duration = driver.execute_script("return arguments[0].duration;", active_video)
            #! cheak the duration is valid or not
            if vid_duration and float(vid_duration) > 0 and vid_duration != float('inf'):
                duration = float(vid_duration)
            else:
                print("Invalid duration detected, using 5s default.")
                
            print(f"Reel duration: {duration:.2f}s")

            
            if i == 0:
                try:
                    sound_btn = driver.find_element(By.XPATH, "//*[contains(@aria-label, 'Audio')]")
                    sound_btn.click()
                    print("Clicked sound button (once).")
                except:
                    print("No sound button found or already unmuted.")

        else:
            print("No file found. Default 5s wait.")

    except Exception as e:
        print(f"Error finding video: {e}")
        print("Failsafe: i am waiting for 5 seconds...")

    #! Wait for the duration of the reel minus a small buffer
    wait_time = max(1.0, duration - 0.5) 
    print(f"Waiting for {wait_time:.2f} seconds...")
    time.sleep(wait_time)

    #!Page Down key
    print("Swiping to next reel...")
    body_element.send_keys(Keys.PAGE_DOWN)

    #small delay to allow next reel to load
    time.sleep(0.5) 


print(f"Finished watching {reels_to_watch} reels. Closing.")
driver.quit()