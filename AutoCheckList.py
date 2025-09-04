import os
import re
import datetime
from tkinter import Tk, Button, Label, filedialog, messagebox

def select_folder():
    folder_selected = filedialog.askdirectory()
    if not folder_selected:
        return  
    folder_label.config(text=f"Selected Folder: {folder_selected}")
    global folder_path
    folder_path = folder_selected

def process_files():
    if not folder_path:
        messagebox.showerror("Error", "Please select a folder first")
        return

    output_folder = os.path.join(folder_path, "output")
    log_file_path = os.path.join(output_folder, "process_log.txt")
    
    os.makedirs(output_folder, exist_ok=True)

    xml_files = [f for f in os.listdir(folder_path) if f.endswith('.xml')]

    if not xml_files:
        messagebox.showinfo("No Files", "No XML files found in the selected folder.")
        return

    with open(log_file_path, "w", encoding="utf-8") as log_file:
        log_file.write(f"XML Processing Log - {datetime.datetime.now()}\n")
        log_file.write("="*50 + "\n")

        for file_name in xml_files:
            file_path = os.path.join(folder_path, file_name)
            try:
                process_xml(file_name, file_path, output_folder, log_file)
            except Exception as e:
                log_file.write(f"ERROR: Failed to process {file_name} - {str(e)}\n")
        
        log_file.write("\nProcessing Completed.\n")

    messagebox.showinfo("Success", "Files processed and saved in 'Output' folder. Log file created.")

def process_xml(file_name, file_path, output_folder, log_file):
    with open(file_path, 'r', encoding='utf-8') as file:
        xml_content = file.read()

    match = re.search(r'_(\d+)_([A-Za-z_]+)\.xml$', file_name)
    if match:
        suffix_part = match.group(2)
        if suffix_part in ["A","L", "B", "S", "J_b"]:
            xml_content = apply_replacements_category_1(xml_content)
            log_file.write(f"{file_name} - Category 1 replacements applied\n")
        else:  
            xml_content = apply_replacements_category_2(xml_content)
            log_file.write(f"{file_name} - Category 2 replacements applied\n")

    xml_content = apply_general_replacements(xml_content)
    log_file.write(f"{file_name} - General replacements applied\n")

    output_file = os.path.join(output_folder, file_name)
    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(xml_content)

    print(f"Processed: {file_path} -> {output_file}")

def apply_replacements_category_1(xml_content):
    # Define replacements for "A","L", "B", "S" and "J_b" files
    xml_content = xml_content.replace(",</name>", "</name>,")
    xml_content = xml_content.replace("</note>‘", "</note> ‘")
    xml_content = xml_content.replace("</note>“", "</note> “")
    xml_content = xml_content.replace("</note>[", "</note> [")
    xml_content = xml_content.replace("</note><", "</note> <")
    xml_content = xml_content.replace("</note>=", "</note> =")
    xml_content = xml_content.replace("</note><note", "</note>&#160;<note")
    xml_content = xml_content.replace("<super>, </super><note", "<super>,</super>&#160;<note")
    xml_content = xml_content.replace("<label>-</label>", "<label>–</label>")
    xml_content = xml_content.replace("-</strong>", "–</strong>")
    xml_content = xml_content.replace("#</emphasis>", "</emphasis>#")
    xml_content = xml_content.replace("#-</strong>#", "</strong>#–#")
    xml_content = xml_content.replace('<?xml-stylesheet type="text/xsl" href="WKBWX.xsl"?>', '<!DOCTYPE article PUBLIC "-//WKB//DTD SL article comment//EN" "sl_comment.dtd">')
    return xml_content

def apply_replacements_category_2(xml_content):
    # Define replacements for "J_a" files
    xml_content = xml_content.replace("</it>(", "</it> (")
    xml_content = xml_content.replace("</functie><al> ", "</functie><al>&#160;")
    xml_content = xml_content.replace("-</lnr>", "–</lnr>")
    xml_content = xml_content.replace("<nr>-</nr>", "<nr>–</nr>")
    xml_content = xml_content.replace("<al><it>-", "<al><it>–")
    xml_content = xml_content.replace("<it>-", "<it>–")
    xml_content = xml_content.replace('<?xml-stylesheet type="text/xsl" href="WKBWX.xsl"?>', '<!DOCTYPE jurisr PUBLIC "-//WKB//DTD Jurisprudence XML//NL" "jurisr.dtd">')
    return xml_content

def apply_general_replacements(xml_content):
    # Define replacements that apply to all XML files
    xml_content = xml_content.replace(" - ", " – ")
    xml_content = xml_content.replace(" -&#160;", " –&#160;")
    xml_content = xml_content.replace("&#160;-", "&#160;–")
    xml_content = xml_content.replace("[amp]nbsp;", "&#160;")
    xml_content = xml_content.replace("[~amp]amp;", "&amp;")
    xml_content = xml_content.replace("[amp]", "&")
    xml_content = xml_content.replace("[~amp]", "&")
    xml_content = xml_content.replace("<sup>", "<super>")
    xml_content = xml_content.replace("</sup>", "</super>")
    xml_content = xml_content.replace("n°<super>s</super>", "n<super>os</super>")
    xml_content = xml_content.replace("n<super>o</super>", "n°")  # Degree sign (Alt+0176)
    xml_content = xml_content.replace("n<super>0</super>", "n°")  # Degree sign (Alt+0176)
    xml_content = xml_content.replace("</super><super>", "")  # Remove unnecessary tags
    xml_content = xml_content.replace(' "> ', '">')  # Remove SPACE">
    xml_content = xml_content.replace("<al>-", "<al>–")
    xml_content = xml_content.replace("<al><strong>-", "<al><strong>–")
    xml_content = xml_content.replace("( …)", "(…)")
    xml_content = xml_content.replace(" -,", " –,")  # Check with source - "en"/"et"
    xml_content = xml_content.replace("„", "“")  # Opening quote
    xml_content = xml_content.replace(" x ", " × ")  # Multiply sign (only for PDFs)
    xml_content = xml_content.replace("“ ", "“")  # Delete space after opening quotes
    xml_content = xml_content.replace(" ”", "”")  # Delete space before closing quotes
    xml_content = xml_content.replace("‘ ", "‘")  # Delete space after opening quotes
    xml_content = xml_content.replace(" ’", "’")  # Delete space before closing quotes
    xml_content = xml_content.replace("« ", "«&#160;")
    xml_content = xml_content.replace(" »", "&#160;»")
    xml_content = xml_content.replace("“&#160;", "“")
    xml_content = xml_content.replace("&#160;”", "”")
    xml_content = xml_content.replace("‘&#160;", "‘")
    xml_content = xml_content.replace("&#160;’", "’")
    return xml_content

def create_ui():
    global folder_label
    global folder_path
    folder_path = ""

    root = Tk()
    root.title("XML Checklist Processor")
    root.geometry("500x250")
    root.configure(bg='#1c2b4b')  # Dark blue background

    folder_label = Label(root, text="No Folder Selected", bg='#1c2b4b', fg='#ffffff', font=("Helvetica", 12))
    folder_label.pack(pady=20)

    select_button = Button(root, text="Select Folder", command=select_folder, bg='#0066cc', fg='#ffffff', font=("Helvetica", 14), relief="flat", activebackground='#005bb5')
    select_button.pack(pady=15, ipadx=10, ipady=5)

    process_button = Button(root, text="Process Files", command=process_files, bg='#28a745', fg='#ffffff', font=("Helvetica", 14), relief="flat", activebackground='#218838')
    process_button.pack(pady=10, ipadx=10, ipady=5)

    footer_label = Label(root, text="XML Checklist © 2024", bg='#1c2b4b', fg='#cccccc', font=("Helvetica", 10))
    footer_label.pack(side="bottom", pady=10)

    root.mainloop()

# Run the UI
create_ui()
