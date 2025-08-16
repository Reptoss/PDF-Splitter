import os   #os has all the interactions with Operating System like paths and stuff
from PyPDF2 import PdfReader, PdfWriter     #to read / write with PDFs

def split_pdf(file_path, names: list):

    #creates new folder to store the split pages in downloads
    base_name = os.path.splitext(os.path.basename(file_path))[0]        #gets file name without path and extension 
    downloads_dir = os.path.join(os.path.expanduser("~"), "Downloads")  #creates path to users download file
    output_folder = os.path.join(downloads_dir, base_name + "_pages")   #creates a folder in user downloads to store the pages

    os.makedirs(output_folder, exist_ok=True)   #creates the folder if it isn't already there

    reader = PdfReader(file_path)       #reads the PDF at file path
    total_pages = len(reader.pages)     #number of pages

    #splits each page
    for i in range(total_pages):
        writer = PdfWriter()                #new PDF
        writer.add_page(reader.pages[i])    #adds a new page to the newly created PDF (page i of original) 

        output_path = os.path.join(output_folder, "page_" + str(i + 1) + ".pdf")    #creates file path to save the PDF file
        if len(names) > 0 and len(names) > i: 
            output_path = os.path.join(output_folder, names[i] + ".pdf")    #changes name of the PDF to custom name from user
        
        with open(output_path, "wb") as output_file:    #complex, dont fully understand - opens file at that path, save the PDF there, then closes the file
            writer.write(output_file)

        print("Saved: " + output_path)  #prints what is saved

    print("\nDone. " + str(total_pages) + " pages saved in '" + output_folder + "'")    #prints where it is saved

if __name__ == "__main__":
    
    input_path = input("Enter path to PDF file: ").strip().strip('"')   #takes the path to the PDF file as input
    if not os.path.exists(input_path):              #error if not found
        print("File not found.")
    elif not input_path.lower().endswith(".pdf"):   #error if not a PDF
        print("Not a PDF file.")
    else:
        print("Type name of each PDF file, hit enter after each file name. Type STOP to stop.")     #so that user can custom name their files
        stop = False
        names = []
        while(not stop):    
            inp = input("Enter a file name here: ")
            names.append(inp)
            if inp == "STOP":
                names.remove(inp)
                stop = True
        split_pdf(input_path, names)    #calls the function
