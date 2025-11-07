import os
import time
from flask import Flask, request, jsonify
from playwright.sync_api import sync_playwright

# --- Environment setup for Render ---
os.environ["PLAYWRIGHT_BROWSERS_PATH"] = "0"  # Force internal browser usage

app = Flask(__name__)

def runPlaywright(createShowPage_type,page_name_key_word, tag, site_uid_input,tgid_input,
                  header_seach_input,footer_seach_input,title,description,
                  focus_keywords,collection_id,mb_category,subCategory,mb_type,
                  page_type,city_code,country):
    """Runs Prismic automation using Playwright (headless Chromium)"""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        context = browser.new_context()
        page = context.new_page()

        url = "https://prismic.io/"
        page.goto(url, timeout=60000)
        page.wait_for_timeout(5000)

        # Accept cookies (if present)
        try:
            page.evaluate("""document.querySelector("#usercentrics-root")
                ?.shadowRoot?.querySelector('[data-testid="uc-accept-all-button"]')?.click();""")
        except:
            pass

        # --- Login Flow ---
        page.click('xpath=/html/body/div[1]/div/div/header/div/nav/div[2]/div[1]/a[1]')
        page.fill('xpath=/html/body/main/section/div/div/div/div[1]/div/form/div[1]/div/div[1]/div[1]/input',
                  'ayush.das@headout.com')
        page.click('xpath=/html/body/main/section/div/div/div/div[1]/div/form/div[2]/button')
        page.fill('xpath=/html/body/main/section/div/div/div/form/div[1]/div/div[2]/div[1]/input',
                  'he@dout-ayush1')
        page.click('xpath=/html/body/main/section/div/div/div/form/div[3]/button')

        # Wait for repo list and click first repo
        page.wait_for_selector('xpath=/html/body/section/div/section/div/div[3]/a', timeout=60000)
        page.click('xpath=/html/body/section/div/section/div/div[3]/a')

        # --- Create new page ---
        page.wait_for_selector('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div[1]/div/div/div[2]/button[4]', timeout=60000)
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div[1]/div/div/div[2]/button[4]')
        page.fill('xpath=/html/body/div[5]/section/div/div[1]/div/div[1]/div/input', createShowPage_type)
        page.click('xpath=/html/body/div[5]/section/div/div[2]/div/div/div/div[2]')

        # Page name
        page.fill('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[1]/div/div[1]/div[2]/input', page_name_key_word)

        # Tag field
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[1]/div[2]/div/div/div/input')
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[1]/div[2]/div/div/div/input', tag)
        page.wait_for_timeout(1000)
        page.click('xpath=//*[@id="root"]/div[3]/div[1]/div/div/div/div/div[1]/div[2]/div[2]/div/div[2]/div/div/div[1]/div/p')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[1]/div[1]')

        # Site UID + TGID
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[1]/div/div[2]/div/input', site_uid_input)
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[2]/div/div[2]/div/input', tgid_input)

        # Header
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[2]/div[1]/div/div/span[3]/a')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div/div/div[2]/div/div/input')
        page.fill('xpath=/html/body/div[5]/section/div/div/div/div[1]/div/div[1]/div/input', header_seach_input)
        page.click('xpath=/html/body/div[5]/section/div/div/div/div[4]/div')

        # Footer
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[2]/div[1]/div/div/span[4]/a')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div/div/div[2]/div/div/input')
        page.fill('xpath=/html/body/div[5]/section/div/div/div/div[1]/div/div[1]/div/input', footer_seach_input)
        page.click('xpath=/html/body/div[5]/section/div/div/div/div[4]/div')

        # Meta section
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[2]/div[1]/div/div/span[5]/a')
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[1]/div/div[2]/div/div/p', title)
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[2]/div/div[2]/div/div/p', description)
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[3]/div/div[2]/div/div/p', focus_keywords)

        # MB Category
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[2]/div[1]/div/div/span[6]/a')
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[3]/div/div[2]/div/div/p', collection_id)
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[4]/div/div[2]/button')
        page.click(f"xpath=//span[contains(text(),'{mb_category}')]")

        # Subcategory
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/nav/div[1]')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[5]/div/div[2]/button')
        page.click(f"xpath=//span[contains(text(),'{subCategory}')]")

        # MB Type
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/nav/div[1]')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[8]/div/div[2]/button')
        page.click(f"xpath=//span[contains(text(),'{mb_type}')]")

        # Page Type
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/nav/div[1]')
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[9]/div/div[2]/button')
        page.click(f"xpath=//span[contains(text(),'{page_type}')]")

        # City and Country
        page.fill('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[6]/div/div[2]/div/div/p', city_code)
        page.click('xpath=/html/body/div[1]/div[3]/div[1]/div/div/div/div/div[2]/fieldset/div/div[7]/div/div[2]/button')
        page.click(f"xpath=//span[contains(text(),'{country}')]")

        # Save & Publish
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[3]/div/button')
        page.click('xpath=/html/body/div[1]/div[3]/div[2]/div[2]/div/div[3]/div[2]/div[1]/button[1]')

        time.sleep(5)
        response_msg = f"{page_name_key_word} is published!"
        print(response_msg)

        browser.close()
        return {"message": response_msg}


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy"}), 200


@app.route('/run-selenium', methods=['POST'])
def run_script():
    """Accepts JSON and runs the Playwright automation"""
    try:
        data = request.get_json()
        required_fields = [
            "createShowPage_type","page_name_key_word","tag","site_uid_input",
            "tgid_input","header_seach_input","footer_seach_input","title",
            "description","focus_keywords","collection_id","mb_category",
            "subCategory","mb_type","page_type","city_code","country"
        ]
        missing = [k for k in required_fields if not data.get(k)]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        result = runPlaywright(**data)
        return jsonify(result), 200

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
