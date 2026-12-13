# កុំព្យូទ័រផ្ទាល់ខ្លួន (Your own PC) · ការរៀបចំបរិស្ថាននិម្មិត

**ផ្លូវរៀនក្នុងថ្នាក់។** សប្ដាហ៍ទី 7 ចាប់ផ្ដើមដោយក្តារ Gradio ក្នុង Colab។ សប្ដាហ៍ទី 8 ទាញយក ZIP ពន្លា បើក terminal ក្នុងថតមេរបស់ `my_app/` ហើយប្រើ `python my_app/screen.py`។ បិទដោយ Ctrl+C មុនប្ដូរអេក្រង់។ Menu ជាជម្រើស។ ប្រើតែទិន្នន័យប្រឌិត។

អ្នកអាចរៀនវគ្គសិក្សាទាំងមូលនៅក្នុង **Google Colab** (ជម្រើស default នៅក្នុង browser របស់អ្នក ដោយមិនចាំបាច់ដំឡើងអ្វីទេ) ឬ **នៅលើកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក**។ ទំព័រនេះណែនាំអ្នកឱ្យរៀបចំកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នកម្ដងមួយជំហាន ដោយប្រើ **បរិស្ថាននិម្មិត (virtual environment / venv)** តូចមួយ (`venv`) ដែលមិនត្រូវការសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីន (administrator rights) ឡើយ។

អ្នកមិនចាំបាច់សម្រេចចិត្តតែម្ដង សម្រាប់មួយឆមាសពេញនោះទេ។ អ្នកអាចចាប់ផ្ដើមនៅក្នុង Colab រួចផ្លាស់ទី folder របស់អ្នកមកកុំព្យូទ័រនៅពេលក្រោយ ឬផ្លាស់ទីវាត្រឡប់ទៅវិញក៏បាន។

## Colab ឬកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក?

| | **Google Colab (ជម្រើស default)** | **កុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក** |
|---|---|---|
| **អ្វីដែលត្រូវដំឡើង** | គ្មានទេ — ត្រូវការតែ web browser និងគណនី Google មួយប៉ុណ្ណោះ | Python 3.10+ និង folder វគ្គសិក្សាមួយ (ប្រហែល 10 នាទី ធ្វើតែម្ដងគត់) |
| **Internet** | ត្រូវការនៅពេលអ្នកកំពុងធ្វើការ | ត្រូវការតែម្ដងពេលដំឡើង · បន្ទាប់ពីនោះ អ្វីៗទាំងអស់ដំណើរការដោយគ្មាន internet (offline) |
| **កន្លែងរក្សាទុក file របស់អ្នក** | Google Drive (`MyDrive/my_foodbridge` ឬ `MyDrive/my_app`) | folder មួយលើកុំព្យូទ័រយួរដៃរបស់អ្នក (ឧទាហរណ៍ `Documents/foodbridge_course`) |
| **កម្មវិធីតូចសប្ដាហ៍ទី 7–8 (`my_app/`)** | ដំណើរការនៅក្នុង notebook រួមទាំងអេក្រង់ Gradio | ដំណើរការទាំងក្នុង notebook **និង** ដោយផ្ទាល់ចេញពី terminal (`tests.py`, `menu.py`, `screen.py`) |
| **Final project · អេក្រង់ Track B** | **Gradio** | **Gradio**, **Streamlit** ឬ **tkinter** |
| **សមស្របបំផុតនៅពេល …** | អ្នកមិនចង់រៀបចំអ្វីសោះ ឬអ្នកប្រើកុំព្យូទ័ររួមគ្នា | internet របស់អ្នកដាច់ញឹកញាប់ អ្នកចង់ធ្វើការក្នុង VS Code ឬអ្នកជ្រើស Streamlit / tkinter សម្រាប់ Track B |

ប្រសិនបើអ្នកជ្រើស Colab សូមត្រឡប់ទៅ [ការរៀបចំ · ជម្រើស A](SETUP.md)។ ប្រសិនបើអ្នកជ្រើសកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក សូមធ្វើតាមជំហានទី 1–5 ខាងក្រោមតែម្ដងគត់។

## ហេតុអ្វីបានជាត្រូវប្រើបរិស្ថាននិម្មិត (`venv`)?

នៅលើកុំព្យូទ័រមួយ គម្រោងខុសៗគ្នាអាចត្រូវការ Python library (បណ្ណាល័យកូដ) កំណែខុសៗគ្នា។ ការដំឡើង library ចូលទៅក្នុងកុំព្យូទ័រទាំងមូល អាចបង្កឱ្យប៉ះទង្គិចគ្នា ឬទាមទារសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីន (administrator rights)។

**បរិស្ថាននិម្មិត (virtual environment / venv)** គឺគ្រាន់តែជា folder ឯកជនតូចមួយឈ្មោះ `.venv` ដែលស្ថិតនៅក្នុង folder វគ្គសិក្សារបស់អ្នកប៉ុណ្ណោះ។ វាផ្ទុកច្បាប់ចម្លងស្អាតមួយនៃ Python និង library ទាំងឡាយ **សម្រាប់តែវគ្គសិក្សានេះប៉ុណ្ណោះ** ដោយមិនប៉ះពាល់អ្វីផ្សេងទៀតនៅលើកុំព្យូទ័ររបស់អ្នកឡើយ។

---

## រៀបចំកុំព្យូទ័ររបស់អ្នកតែម្ដង (ជំហានទី 1–5)

សូមធ្វើតាមជំហានដោយដៃខាងក្រោម ប្រសិនបើអ្នកអាចធ្វើបាន៖ ការវាយពាក្យបញ្ជា (command) ខ្លីៗទាំងប្រាំនេះ ជួយឱ្យអ្នកឃើញអ្វីដែលកំពុងកើតឡើង ហើយធ្វើឱ្យបញ្ហា (error) ណាមួយងាយស្រួលកែ។ (ប្រសិនបើអ្នកចង់ប្រើផ្លូវកាត់ដោយចុចតែម្ដង បន្ទាប់ពីដំឡើង Python រួច សូមរំលងទៅផ្នែក **ផ្លូវកាត់បន្ថែម (ស្រេចចិត្ត) · Script រៀបចំដោយចុចតែម្ដង** នៅខាងក្រោម។)

### ជំហានទី 1 · ដំឡើង Python 3.10 ឬថ្មីជាងនេះ

1. ចូលទៅកាន់ [python.org/downloads](https://www.python.org/downloads/) ហើយទាញយក **Python 3** កំណែចុងក្រោយ (កំណែណាក៏បាន **ចាប់ពី 3.10 ឬថ្មីជាងនេះ** ដូចជា 3.12 ឬ 3.13)។
2. បើកដំណើរការកម្មវិធីដំឡើង (installer)៖
   - **Windows:** នៅលើ **អេក្រង់ដំបូង** នៃកម្មវិធីដំឡើង សូមធីកប្រអប់ **"Add python.exe to PATH"** នៅផ្នែកខាងក្រោម រួចចុច **Install Now**។ (ការធ្វើបែបនេះមិនត្រូវការសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីនទេ។)
   - **macOS:** បើក file `.pkg` ដែលបានទាញយក ហើយចុចបន្តតាមជំហានធម្មតា។
3. បើកផ្ទាំង terminal **ថ្មី** មួយ ដើម្បីឱ្យវាស្គាល់ Python ដែលទើបដំឡើងថ្មី៖
   - **Windows:** ចុចគ្រាប់ចុច **Windows** វាយពាក្យ `PowerShell` រួចចុច **Enter**។
   - **macOS:** ចុច **Cmd + Space** វាយពាក្យ `Terminal` រួចចុច **Enter**។
4. ពិនិត្យកំណែ (version) Python របស់អ្នក៖
   - **Windows:**
     ```text
     py --version
     ```
   - **macOS / Linux:**
     ```text
     python3 --version
     ```
   អ្នកគួរតែឃើញ `Python 3.10...` ឬខ្ពស់ជាងនេះ (ឧទាហរណ៍ `Python 3.12.8` ឬ `Python 3.13.2`)។ ប្រសិនបើអ្នកឃើញ `3.9` ឬ "not found" សូមមើលផ្នែក **ពេលមានបញ្ហា** នៅផ្នែកខាងក្រោមបំផុតនៃទំព័រនេះ។

### ជំហានទី 2 · បង្កើត folder វគ្គសិក្សាតែមួយ

ចូរដាក់ file ទាំងអស់នៃវគ្គសិក្សារបស់អ្នកនៅក្នុង folder ធម្មតាតែមួយ ដូចជា `Documents/foodbridge_course`។

1. បង្កើត folder មួយឈ្មោះ `foodbridge_course` នៅក្នុង folder `Documents` របស់អ្នក។
2. ចុចកណ្ដុរស្ដាំលើ [`requirements.txt`](/downloads/local/requirements.txt) → **Save link as…** រួចរក្សាទុកវានៅក្នុង `foodbridge_course` (សូមពិនិត្យឱ្យច្បាស់ថា file នោះមានឈ្មោះ `requirements.txt` មិនមែន `requirements.txt.txt` ទេ)។
3. ប្ដូរទីតាំង terminal របស់អ្នកចូលទៅក្នុង folder នោះ៖
   - **Windows (PowerShell ឬ `cmd`):**
     ```text
     cd "$HOME\Documents\foodbridge_course"
     ```
     *(គន្លឹះ៖ នៅក្នុង Windows File Explorer អ្នកក៏អាចបើក folder នោះ ចុចកណ្ដុរស្ដាំលើកន្លែងទំនេរ រួចចុច **Open in Terminal** បានដែរ។)*
   - **macOS / Linux:**
     ```text
     cd ~/Documents/foodbridge_course
     ```
     *(គន្លឹះ៖ នៅក្នុង macOS Finder អ្នកក៏អាចចុចកណ្ដុរស្ដាំលើ folder នោះ រួចចុច **New Terminal at Folder** បានដែរ។)*

### ជំហានទី 3 · បង្កើតបរិស្ថាននិម្មិត (`.venv`)

នៅក្នុង folder `foodbridge_course` របស់អ្នក ចូរដំណើរការពាក្យបញ្ជា៖

- **Windows:**
  ```text
  py -m venv .venv
  ```
- **macOS / Linux:**
  ```text
  python3 -m venv .venv
  ```

សូមរង់ចាំពីរបីវិនាទី រហូតដល់បន្ទាត់វាយពាក្យបញ្ជា (prompt) លោតមកវិញ។ Python បានបង្កើត folder មួយឈ្មោះ `.venv` នៅក្នុង folder វគ្គសិក្សារបស់អ្នករួចហើយ។ (នៅលើ macOS និង Linux រាល់ folder ដែលចាប់ផ្ដើមដោយសញ្ញាចុច `.` ត្រូវបានលាក់នៅក្នុង Finder · នោះជារឿងធម្មតាទេ។)

### ជំហានទី 4 · បើកដំណើរការ (activate) បរិស្ថាននិម្មិត

ការបើកដំណើរការ (activate) គឺជាការប្រាប់ផ្ទាំង terminal បច្ចុប្បន្នរបស់អ្នកឱ្យប្រើ Python ដែលនៅខាងក្នុង `.venv`។ ចូរដំណើរការពាក្យបញ្ជាសម្រាប់ terminal របស់អ្នក៖

- **Windows (PowerShell):**
  ```text
  .venv\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt / `cmd`):**
  ```text
  .venv\Scripts\activate.bat
  ```
- **macOS / Linux:**
  ```text
  source .venv/bin/activate
  ```

សូមមើលនៅដើមបន្ទាត់នៃ terminal របស់អ្នក។ ឥឡូវនេះ អ្នកគួរតែឃើញ **`(.venv)`** នៅខាងឆ្វេង៖

```text
(.venv) PS C:\Users\you\Documents\foodbridge_course>
```

**តើ Windows PowerShell បង្ហាញសារពណ៌ក្រហម "running scripts is disabled on this system" មែនទេ?**
Windows ទប់ស្កាត់ script `.ps1` នៅលើកុំព្យូទ័រថ្មី រហូតទាល់តែអ្នកអនុញ្ញាតឱ្យដំណើរការ script ក្នុងម៉ាស៊ីនសម្រាប់គណនីអ្នកប្រើរបស់អ្នក។ ចូរដំណើរការពាក្យបញ្ជានេះ **តែម្ដងគត់** នៅក្នុង PowerShell (មិនត្រូវការសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីនទេ)៖

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

ប្រសិនបើ PowerShell សួរបញ្ជាក់ សូមវាយ `Y` រួចចុច **Enter**។ បន្ទាប់មក ចូរដំណើរការ `.venv\Scripts\Activate.ps1` ម្ដងទៀត។

### ជំហានទី 5 · ដំឡើង library របស់វគ្គសិក្សា និងពិនិត្យពួកវា

សូមប្រាកដថា **`(.venv)`** កំពុងបង្ហាញនៅដើមបន្ទាត់ terminal របស់អ្នក។ (នៅពេល `.venv` កំពុងដំណើរការ ពាក្យបញ្ជាគឺ `python` និង `pip` ដូចគ្នាទាំងនៅលើ Windows និង macOS។)

1. ដំឡើង library របស់វគ្គសិក្សាពី `requirements.txt`៖
   ```text
   pip install -r requirements.txt
   ```
   ពាក្យបញ្ជានេះដំឡើង **Gradio**, **Streamlit**, **Jupyter Notebook** និង **Matplotlib**។ ការដំឡើងលើកដំបូងចំណាយពេលពីពីរទៅប្រាំនាទី អាស្រ័យលើល្បឿន internet របស់អ្នក។
2. ពិនិត្យថា Python អាចទាញយក library ទាំងនោះមកប្រើបាន៖
   ```text
   python -c "import gradio, streamlit"
   ```
   ប្រសិនបើគ្មានសារពណ៌ក្រហមលោតឡើង ហើយបន្ទាត់ prompt ត្រឡប់មកវិញធម្មតា នោះការរៀបចំរបស់អ្នករួចរាល់ហើយ!

---

## ផ្លូវកាត់បន្ថែម (ស្រេចចិត្ត) · Script រៀបចំដោយចុចតែម្ដង

បន្ទាប់ពីអ្នកធ្វើ **ជំហានទី 1** រួច (ដំឡើង Python 3.10+ ពី python.org) script ខ្លីៗទាំងនេះជួយធ្វើជំហានទី 3 និងទី 5 ជូនអ្នកដោយស្វ័យប្រវត្តិ។ ពួកវា **មិនត្រូវការសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីនទេ** ហើយប៉ះតែ folder វគ្គសិក្សារបស់អ្នកប៉ុណ្ណោះ។ អ្នកអាចបើក file ណាមួយក្នុង Notepad ឬ TextEdit ដើម្បីអានគ្រប់បន្ទាត់ពន្យល់នៅក្នុងនោះបាន។

1. ដាក់ [`requirements.txt`](/downloads/local/requirements.txt) នៅក្នុង folder វគ្គសិក្សារបស់អ្នក។
2. ទាញយក script សម្រាប់កុំព្យូទ័ររបស់អ្នក ដាក់ចូលក្នុង folder **ដដែល** នោះ៖
   - **Windows:** រក្សាទុក [`setup_windows.bat`](/downloads/local/setup_windows.bat) នៅក្បែរ `requirements.txt` រួចចុចពីរដង (double-click) លើ `setup_windows.bat`។
   - **macOS:** រក្សាទុក [`setup_mac.sh`](/downloads/local/setup_mac.sh) នៅក្បែរ `requirements.txt` បើក Terminal នៅក្នុង folder នោះ ហើយដំណើរការ៖
     ```text
     bash setup_mac.sh
     ```
3. នៅពេល script បង្ហាញពាក្យ `Done` សូមបើកដំណើរការ (activate) `.venv` រាល់ពេលដែលអ្នកបើក terminal ដើម្បីធ្វើការ (ជំហានទី 4 ខាងលើ)។

---

## បើក notebook ប្រចាំសប្ដាហ៍នៅលើកុំព្យូទ័ររបស់អ្នក

នៅ [ទំព័រដើមរបស់វគ្គសិក្សា](README.md) សូមចុច **.ipynb** នៅក្នុងជួរឈរ **ទាញយក (Download)** ហើយរក្សាទុក notebook របស់សប្ដាហ៍នោះទៅក្នុង folder វគ្គសិក្សារបស់អ្នក (`foodbridge_course`)។ អ្នកមានវិធីល្អពីរយ៉ាងដើម្បីបើកវា៖

### ជម្រើសទី 1 · VS Code (ពេញនិយមសម្រាប់កែ file `.py` ផងដែរ)

1. ដំឡើង [Visual Studio Code](https://code.visualstudio.com/) ហើយបើកវា។
2. ចុចរូបតំណាង **Extensions** នៅរបារខាងឆ្វេង រួចដំឡើង **Python** និង **Jupyter** (ទាំងពីរជារបស់ Microsoft)។
3. ចុច **File → Open Folder…** ហើយបើក folder `foodbridge_course` របស់អ្នក។
4. ចុចលើ file `.ipynb` របស់សប្ដាហ៍នោះ ដើម្បីបើកវា។
5. ចុច **Select Kernel** នៅផ្នែកខាងលើស្ដាំនៃ notebook → **Python Environments** → ជ្រើសរើស **`.venv`**។

### ជម្រើសទី 2 · Jupyter Notebook នៅក្នុង web browser របស់អ្នក

1. បើក terminal នៅក្នុង folder `foodbridge_course` របស់អ្នក ហើយបើកដំណើរការ `.venv` (ត្រូវតែឃើញ `(.venv)`)។
2. ដំណើរការ៖
   ```text
   jupyter notebook
   ```
3. web browser របស់អ្នកនឹងបើកទំព័រក្នុងម៉ាស៊ីនមួយ ដែលរាយបញ្ជី file នៅក្នុង folder វគ្គសិក្សារបស់អ្នក។ សូមចុចលើ file `.ipynb` របស់សប្ដាហ៍នោះ។
4. នៅពេលអ្នកធ្វើការចប់ សូមរក្សាទុក (save) notebook របស់អ្នក ត្រឡប់ទៅ terminal វិញ រួចចុច **Ctrl + C** (បន្ទាប់មកវាយ `y`) ដើម្បីបញ្ឈប់ Jupyter។

### របៀបដែល setup cell ដំណើរការនៅលើកុំព្យូទ័ររបស់អ្នក

ចូរ Run cell ទីមួយនៃគ្រប់ notebook (**▶ សូម run cell នេះមុនគេ (setup)**) ដូចនៅក្នុង Colab ដែរ។ នៅលើកុំព្យូទ័ររបស់អ្នក វារំលង Google Drive ពន្លា (unpack) `foodbridge_kit/` ហើយរក្សាទុក folder គម្រោងរបស់អ្នក (`my_foodbridge/` នៅសប្ដាហ៍ទី 4–6 និង Track A · `my_app/` នៅសប្ដាហ៍ទី 7–8 និង Track B) **នៅជាប់នឹង notebook ផ្ទាល់** ក្នុង folder វគ្គសិក្សារបស់អ្នក។

---

## ដំណើរការកម្មវិធីតូច (`my_app/`) ចេញពី terminal

នៅសប្ដាហ៍ទី 7–8 (និង Final project **Track B · កម្មវិធីផ្ទាល់ខ្លួនរបស់អ្នក**) អ្នកបង្កើតកម្មវិធីផ្ទាល់ខ្លួនរបស់អ្នកនៅក្នុង `my_app/`។

**វិធានសំខាន់៖** ត្រូវដំណើរការពាក្យបញ្ជាចេញពី **folder វគ្គសិក្សារបស់អ្នក — គឺ folder ដែលផ្ទុក `my_app/`** ជានិច្ច (កុំដំណើរការពី *ខាងក្នុង* `my_app/` ឱ្យសោះ) ដោយមាន **`(.venv)`** កំពុងដំណើរការ៖

```text
foodbridge_course/          <-- run your commands here, with (.venv) active
  .venv/
  requirements.txt
  Week_08.ipynb
  my_app/
    logic.py
    tests.py
    menu.py
    screen.py
    screen_streamlit.py     (optional, Track B)
    screen_tk.py            (optional, Track B)
    offers.json
```

នៅពេល `(.venv)` កំពុងដំណើរការនៅក្នុង `foodbridge_course`៖

- **ដំណើរការតេស្តរបស់អ្នក:**
  ```text
  python my_app/tests.py
  ```
- **ដំណើរការ menu អត្ថបទ:**
  ```text
  python my_app/menu.py
  ```
  វាយ `1`, `2`, `3`, `4` ឬ `q` ដើម្បីចាកចេញ។
- **ដំណើរការអេក្រង់លើ browser ដោយប្រើ Gradio** (សប្ដាហ៍ទី 8 និងជម្រើស default សម្រាប់ Track B)៖
  ```text
  python my_app/screen.py
  ```
  Gradio បង្ហាញអាសយដ្ឋានក្នុងម៉ាស៊ីនមួយ ដូចជា `http://127.0.0.1:7860`។ សូមបើកអាសយដ្ឋាននោះនៅក្នុង browser របស់អ្នក។ ចុច **Ctrl + C** នៅក្នុង terminal នៅពេលអ្នកចង់បញ្ឈប់ server។
- **ដំណើរការអេក្រង់លើ browser ដោយប្រើ Streamlit** (ជម្រើស Track B នៅលើកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក)៖
  ```text
  streamlit run my_app/screen_streamlit.py
  ```
  browser របស់អ្នកបើក `http://localhost:8501` (ប្រសិនបើ Streamlit សុំអ៊ីមែលនៅពេលដំណើរការលើកដំបូង សូមចុច **Enter** ដើម្បីទុកវាឱ្យទទេ)។ ចុច **Ctrl + C** នៅក្នុង terminal ដើម្បីបញ្ឈប់វា។
- **ដំណើរការផ្ទាំងកម្មវិធីលើកុំព្យូទ័រដោយប្រើ tkinter** (ជម្រើស Track B នៅលើកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក · មានស្រាប់នៅក្នុង Python)៖
  ```text
  python my_app/screen_tk.py
  ```
  ផ្ទាំងកម្មវិធី (window) មួយនឹងបើកឡើងលើអេក្រង់កុំព្យូទ័រ · សូមបិទផ្ទាំងនោះ ដើម្បីបញ្ឈប់កម្មវិធី។

*(ប្រសិនបើអ្នកជ្រើសរើស Final project **Track A · ប្រើ kit** ជំនួសវិញ folder របស់អ្នកគឺ `my_foodbridge/` · សូមមើលទំព័រ [ការរៀបចំ (Setup)](SETUP.md) សម្រាប់របៀបដំណើរការ `app.py`។)*

---

## ការផ្លាស់ទី `my_app/` រវាង Google Drive និងកុំព្យូទ័ររបស់អ្នក

ដោយសារ `my_app/` គឺគ្រាន់តែជា folder ធម្មតាមួយដែលមាន file `.py` និង `.json` អ្នកអាចផ្លាស់ទីវាទៅមកបានទាំងសងខាង៖

- **ពី Colab (Google Drive) មកកុំព្យូទ័ររបស់អ្នក:**
  1. នៅក្នុង Colab setup cell នៃសប្ដាហ៍ទី 7–8 រក្សាទុក file របស់អ្នកក្នុង Google Drive នៅក្រោម `MyDrive/my_app`។
  2. បើក [Google Drive](https://drive.google.com/) នៅក្នុង browser របស់អ្នក ចុចកណ្ដុរស្ដាំលើ folder **`my_app`** រួចចុច **Download**។
  3. ពន្លា (unzip) file `.zip` ដែលបានទាញយក រួចដាក់ folder `my_app` ចូលទៅក្នុង folder `foodbridge_course` របស់អ្នក។
  4. ពិនិត្យឱ្យច្បាស់ថា `logic.py` ស្ថិតនៅផ្ទាល់ក្នុង `foodbridge_course/my_app/logic.py` (មិនមែននៅត្រួតគ្នាពីរជាន់ជា `my_app/my_app/logic.py` នោះទេ)។
- **ពីកុំព្យូទ័ររបស់អ្នក ត្រឡប់ទៅ Colab (Google Drive) វិញ:**
  1. បើក [Google Drive](https://drive.google.com/) (`MyDrive`)។
  2. ប្រសិនបើមិនទាន់មាន `MyDrive/my_app` ទេ សូមអូស folder `my_app` ពីកុំព្យូទ័ររបស់អ្នក ទម្លាក់ចូលក្នុង `MyDrive`។ ប្រសិនបើមានវារួចហើយ សូមបើក `MyDrive/my_app` រួច upload file `.py` និង `.json` ដែលអ្នកបានកែថ្មី ចូលទៅក្នុងនោះ (ជ្រើស **Replace existing files**)។
  3. បើក notebook របស់អ្នកនៅក្នុង Colab ហើយ Run setup cell។

---

## ការបិទចាកចេញ និងការត្រឡប់មកធ្វើការនៅលើកក្រោយ

- **នៅពេលអ្នកធ្វើការចប់សម្រាប់ថ្ងៃនេះ:** សូមបញ្ឈប់ server ដែលកំពុងដំណើរការដោយចុច **Ctrl + C** រួចបិទចាកចេញពីបរិស្ថាននិម្មិត ដោយវាយ៖
  ```text
  deactivate
  ```
  ពាក្យ `(.venv)` នឹងបាត់ចេញពីបន្ទាត់ prompt (ការបិទផ្ទាំង terminal ក៏ចាកចេញពី `.venv` ដូចគ្នាដែរ)។
- **នៅលើកក្រោយដែលអ្នកធ្វើការលើវគ្គសិក្សានេះ:** អ្នក **មិនបាច់** ដំណើរការ `venv` ឬ `pip install` ម្ដងទៀតទេ — `.venv` និង library ទាំងអស់របស់អ្នក ត្រូវបានរក្សាទុករួចហើយនៅក្នុង folder វគ្គសិក្សារបស់អ្នក។ គ្រាន់តែបើក terminal នៅក្នុង `foodbridge_course` ហើយបើកដំណើរការ (activate) `.venv` ម្ដងទៀតប៉ុណ្ណោះ៖
  - **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
  - **Windows (`cmd`):** `.venv\Scripts\activate.bat`
  - **macOS / Linux:** `source .venv/bin/activate`

---

## ពេលមានបញ្ហា

| អ្វីដែលអ្នកឃើញ | មូលហេតុ និងវិធីដោះស្រាយ |
|---|---|
| `'python'` ឬ `'py' is not recognized` / `command not found` | **Windows:** មិនទាន់បានដំឡើង Python ឬមិនបានធីក **"Add python.exe to PATH"**។ សូមបើកកម្មវិធីដំឡើងពី python.org ម្ដងទៀត (ជ្រើស **Modify** → **Next** → ធីក **Add Python to environment variables**) រួចបើក terminal **ថ្មី** មួយ។ សូមសាក `py --version` ផងដែរ។ **macOS:** មុនពេលបើកដំណើរការ `.venv` សូមវាយ `python3` មិនមែន `python` ទេ · បន្ទាប់ពីដំឡើងពី python.org រួច សូមបិទ Terminal ហើយបើកផ្ទាំងថ្មីមួយ។ |
| បង្ហាញ `Python 3.9...` ឬកំណែចាស់ជាងនេះ | macOS មានភ្ជាប់មកជាមួយនូវ Python 3.9 ចាស់របស់ប្រព័ន្ធ ឬមាន Python ចាស់ស្ថិតនៅមុនគេក្នុង PATH របស់អ្នក។ សូមដំឡើង Python 3.10+ ពី [python.org/downloads](https://www.python.org/downloads/) **បិទ ហើយបើក terminal ឡើងវិញ** រួចពិនិត្យ `python3 --version` (ឬសាក `python3.12 -m venv .venv` នៅលើ macOS, `py -3.12 -m venv .venv` នៅលើ Windows)។ ប្រសិនបើអ្នកបានបង្កើត `.venv` ជាមួយ 3.9 រួចហើយ សូមលុប folder `.venv` នោះចោល រួចបង្កើតវាឡើងវិញ។ |
| PowerShell បង្ហាញថា `running scripts is disabled on this system` | Windows PowerShell ទប់ស្កាត់ file `.ps1` តាមការកំណត់ដើម។ សូមដំណើរការ `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` តែម្ដង វាយ `Y` រួចដំណើរការ `.venv\Scripts\Activate.ps1` ម្ដងទៀត — ឬបើក **Command Prompt (`cmd`)** ជំនួសវិញ ហើយដំណើរការ `.venv\Scripts\activate.bat`។ |
| `pip install` ដំណើរការរួច ប៉ុន្តែលោត `ModuleNotFoundError: No module named 'gradio'` (ឬ `'streamlit'`) | `pip` បានដំឡើងនៅក្រៅ `.venv` ព្រោះ `.venv` មិនទាន់បានបើកដំណើរការ ឬ notebook របស់អ្នកកំពុងប្រើ Python kernel ផ្សេង។ សូមពិនិត្យថាមាន **`(.venv)`** បង្ហាញនៅដើមបន្ទាត់ terminal របស់អ្នក រួចដំណើរការ `pip install -r requirements.txt`។ នៅក្នុង VS Code សូមចុចលើឈ្មោះ kernel នៅខាងលើស្ដាំ ហើយជ្រើស **`.venv`**។ |
| `ImportError: cannot import name 'HfFolder' from 'huggingface_hub'` | Gradio ត្រូវបានដំឡើងនៅលើ **Python 3.9** ដោយគ្មានការកំណត់កំណែលើ `huggingface_hub`។ **ដំណោះស្រាយល្អបំផុត:** ដំឡើង Python 3.10+ ពី python.org លុប `.venv` ចោល រួចបង្កើត `.venv` ឡើងវិញ។ **ដំណោះស្រាយរហ័សនៅលើ Python 3.9** (ដោយមាន `(.venv)` កំពុងដំណើរការ)៖ ដំណើរការ `pip install "huggingface_hub<1.0"`។ |
| `Cannot find empty port` ឬ `Address already in use` | មាន server របស់ Gradio, Streamlit ឬ Jupyter ពីមុន កំពុងដំណើរការនៅឡើយ នៅក្នុងផ្ទាំង terminal ឬ cell នៃ notebook ផ្សេងទៀត។ សូមរក terminal នោះ រួចចុច **Ctrl + C** (ឬបិទផ្ទាំង terminal នោះ) បន្ទាប់មកដំណើរការពាក្យបញ្ជារបស់អ្នកម្ដងទៀត។ |
| Windows Defender Firewall ឬ firewall របស់ macOS លោតផ្ទាំងសួរ នៅពេលចាប់ផ្ដើម Gradio, Streamlit ឬ Jupyter | កម្មវិធីរបស់អ្នកត្រូវការភ្ជាប់តែជាមួយ browser នៅលើ **កុំព្យូទ័រយួរដៃរបស់អ្នកផ្ទាល់** ប៉ុណ្ណោះ (`127.0.0.1` / `localhost`)។ ប្រសិនបើអ្នកគ្មានសិទ្ធិអ្នកគ្រប់គ្រងម៉ាស៊ីនទេ សូមចុច **Cancel** — អាសយដ្ឋានក្នុងម៉ាស៊ីននៅលើ browser របស់អ្នកនៅតែដំណើរការធម្មតា។ នៅលើកុំព្យូទ័រផ្ទាល់ខ្លួនរបស់អ្នក ប្រសិនបើអ្នកចុច **Allow** សូមធីកតែ **Private networks** ប៉ុណ្ណោះ (កុំធីក Public networks នៅពេលប្រើ Wi-Fi ហាងកាហ្វេ ឬសាលាឱ្យសោះ)។ |
| `ModuleNotFoundError: No module named 'tkinter'` (ឬ `'_tkinter'`) | ប្រព័ន្ធ Linux ខ្លះ (និង Python ពី Homebrew នៅលើ macOS) ដាក់កញ្ចប់ `tkinter` ដាច់ដោយឡែក។ **Ubuntu / Debian Linux:** `sudo apt install python3-tk`។ **Fedora:** `sudo dnf install python3-tkinter`។ **macOS:** ដំឡើង Python ពី [python.org/downloads](https://www.python.org/downloads/) (ដែលមានភ្ជាប់ `tkinter` មកជាមួយស្រាប់) ឬដំណើរការ `brew install python-tk` ប្រសិនបើអ្នកបានប្រើ Homebrew។ |
| `can't open file '.../my_app/tests.py'` ឬរកមិនឃើញ `my_app/offers.json` | terminal របស់អ្នកកំពុងស្ថិតនៅខុស folder (ឧទាហរណ៍ នៅខាងក្នុង `my_app/` ផ្ទាល់ ឬនៅក្នុង home folder របស់អ្នក)។ សូមប្រើ `cd` ដើម្បីចូលទៅកាន់ folder វគ្គសិក្សារបស់អ្នក — គឺ folder ដែល **ផ្ទុក** `my_app/` — រួចដំណើរការ `python my_app/tests.py` ពីទីនោះ។ |

នៅតែមិនទាន់ដោះស្រាយបាន? សូមមើល [សំណួរ និងជំនួយ (English)](../CONTRIBUTING.md)។
