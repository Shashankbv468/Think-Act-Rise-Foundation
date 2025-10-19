import os
import time
import tkinter as tk
from tkinter import messagebox
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests

def download_cause_list():
    state = state_entry.get().strip()
    district = district_entry.get().strip()
    court = court_entry.get().strip()
    date = date_entry.get().strip()

    if not (state and district and court and date):
        messagebox.showerror("Error", "Please fill in all fields.")
        return

    try:
        options = webdriver.ChromeOptions()
        # Comment the next line if you want to see the browser open and debug
        # options.add_argument("--headless")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get("https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/")

        wait = WebDriverWait(driver, 20)

        # Try selecting inputs (robust: try-catch each)
        try:
            state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "sess_state_code")))
            state_dropdown.send_keys(state)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            district_dropdown = driver.find_element(By.ID, "sess_dist_code")
            district_dropdown.send_keys(district)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            court_dropdown = driver.find_element(By.ID, "court_complex_code")
            court_dropdown.send_keys(court)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            date_box = driver.find_element(By.ID, "datepicker")
            date_box.clear()
            date_box.send_keys(date)
            time.sleep(0.6)
        except Exception:
            pass

        # Click submit/search (try ID then button text)
        try:
            driver.find_element(By.ID, "submit").click()
        except Exception:
            for b in driver.find_elements(By.TAG_NAME, "button"):
                try:
                    if "search" in (b.text or "").lower() or "submit" in (b.text or "").lower():
                        b.click()
                        break
                except:
                    pass

        time.sleep(5)  # wait for results to load

        # collect PDF links
        pdf_links = []
        for a in driver.find_elements(By.TAG_NAME, "a"):
            href = a.get_attribute("href")
            if href and ".pdf" in href.lower() and href not in pdf_links:
                pdf_links.append(href)

        if not pdf_links:
            messagebox.showinfo("No PDF Found", "No PDF found for this court/date (site may need different selectors).")
            driver.quit()
            return

        # prepare save folder on Desktop
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        safe_court = "".join(c for c in court if c.isalnum() or c in " _-").strip().replace(" ", "_")
        folder_name = f"cause_list_{safe_court}_{date.replace('-', '')}"
        save_folder = os.path.join(desktop, folder_name)
        os.makedirs(save_folder, exist_ok=True)

        # download each pdf
        downloaded = 0
        for i, link in enumerate(pdf_links, start=1):
            try:
                resp = requests.get(link, timeout=60)
                resp.raise_for_status()
                filename = os.path.basename(link.split("?")[0]) or f"cause_{i}.pdf"
                save_path = os.path.join(save_folder, filename)
                with open(save_path, "wb") as f:
                    f.write(resp.content)
                downloaded += 1
            except Exception as e:
                print("Failed to download:", link, e)

        # open save folder (Windows)
        try:
            if os.name == "nt":
                os.startfile(save_folder)
        except Exception:
            pass

        messagebox.showinfo("Success", f"Downloaded {downloaded} PDF(s) to:\n{save_folder}")

    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        try:
            driver.quit()
        except:
            pass


# ---- Tkinter UI ----
root = tk.Tk()
root.title("Court Cause List Downloader")

tk.Label(root, text="State Name").grid(row=0, column=0, sticky="e", padx=4, pady=4)
state_entry = tk.Entry(root, width=40)
state_entry.grid(row=0, column=1, padx=4, pady=4)

tk.Label(root, text="District Name").grid(row=1, column=0, sticky="e", padx=4, pady=4)
district_entry = tk.Entry(root, width=40)
district_entry.grid(row=1, column=1, padx=4, pady=4)

tk.Label(root, text="Court Complex").grid(row=2, column=0, sticky="e", padx=4, pady=4)
court_entry = tk.Entry(root, width=40)
court_entry.grid(row=2, column=1, padx=4, pady=4)

tk.Label(root, text="Date (DD-MM-YYYY)").grid(row=3, column=0, sticky="e", padx=4, pady=4)
date_entry = tk.Entry(root, width=40)
date_entry.grid(row=3, column=1, padx=4, pady=4)

tk.Button(root, text="Download Cause List", command=download_cause_list).grid(row=4, column=1, pady=10)

root.mainloop()
import os
import time
import tkinter as tk
from tkinter import messagebox
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests

def download_cause_list():
    state = state_entry.get().strip()
    district = district_entry.get().strip()
    court = court_entry.get().strip()
    date = date_entry.get().strip()

    if not (state and district and court and date):
        messagebox.showerror("Error", "Please fill in all fields.")
        return

    try:
        options = webdriver.ChromeOptions()
        # Comment the next line if you want to see the browser open and debug
        # options.add_argument("--headless")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get("https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/")

        wait = WebDriverWait(driver, 20)

        # Try selecting inputs (robust: try-catch each)
        try:
            state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "sess_state_code")))
            state_dropdown.send_keys(state)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            district_dropdown = driver.find_element(By.ID, "sess_dist_code")
            district_dropdown.send_keys(district)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            court_dropdown = driver.find_element(By.ID, "court_complex_code")
            court_dropdown.send_keys(court)
            time.sleep(0.6)
        except Exception:
            pass

        try:
            date_box = driver.find_element(By.ID, "datepicker")
            date_box.clear()
            date_box.send_keys(date)
            time.sleep(0.6)
        except Exception:
            pass

        # Click submit/search (try ID then button text)
        try:
            driver.find_element(By.ID, "submit").click()
        except Exception:
            for b in driver.find_elements(By.TAG_NAME, "button"):
                try:
                    if "search" in (b.text or "").lower() or "submit" in (b.text or "").lower():
                        b.click()
                        break
                except:
                    pass

        time.sleep(5)  # wait for results to load

        # collect PDF links
        pdf_links = []
        for a in driver.find_elements(By.TAG_NAME, "a"):
            href = a.get_attribute("href")
            if href and ".pdf" in href.lower() and href not in pdf_links:
                pdf_links.append(href)

        if not pdf_links:
            messagebox.showinfo("No PDF Found", "No PDF found for this court/date (site may need different selectors).")
            driver.quit()
            return

        # prepare save folder on Desktop
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        safe_court = "".join(c for c in court if c.isalnum() or c in " _-").strip().replace(" ", "_")
        folder_name = f"cause_list_{safe_court}_{date.replace('-', '')}"
        save_folder = os.path.join(desktop, folder_name)
        os.makedirs(save_folder, exist_ok=True)

        # download each pdf
        downloaded = 0
        for i, link in enumerate(pdf_links, start=1):
            try:
                resp = requests.get(link, timeout=60)
                resp.raise_for_status()
                filename = os.path.basename(link.split("?")[0]) or f"cause_{i}.pdf"
                save_path = os.path.join(save_folder, filename)
                with open(save_path, "wb") as f:
                    f.write(resp.content)
                downloaded += 1
            except Exception as e:
                print("Failed to download:", link, e)

        # open save folder (Windows)
        try:
            if os.name == "nt":
                os.startfile(save_folder)
        except Exception:
            pass

        messagebox.showinfo("Success", f"Downloaded {downloaded} PDF(s) to:\n{save_folder}")

    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        try:
            driver.quit()
        except:
            pass


# ---- Tkinter UI ----
root = tk.Tk()
root.title("Court Cause List Downloader")

tk.Label(root, text="State Name").grid(row=0, column=0, sticky="e", padx=4, pady=4)
state_entry = tk.Entry(root, width=40)
state_entry.grid(row=0, column=1, padx=4, pady=4)

tk.Label(root, text="District Name").grid(row=1, column=0, sticky="e", padx=4, pady=4)
district_entry = tk.Entry(root, width=40)
district_entry.grid(row=1, column=1, padx=4, pady=4)

tk.Label(root, text="Court Complex").grid(row=2, column=0, sticky="e", padx=4, pady=4)
court_entry = tk.Entry(root, width=40)
court_entry.grid(row=2, column=1, padx=4, pady=4)

tk.Label(root, text="Date (DD-MM-YYYY)").grid(row=3, column=0, sticky="e", padx=4, pady=4)
date_entry = tk.Entry(root, width=40)
date_entry.grid(row=3, column=1, padx=4, pady=4)

tk.Button(root, text="Download Cause List", command=download_cause_list).grid(row=4, column=1, pady=10)

root.mainloop()
