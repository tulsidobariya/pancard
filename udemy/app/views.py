from app import app
from flask import request,render_template
import os
from skimage.metrics import structural_similarity
import imutils
import cv2
from PIL import Image

basedir=os.path.abspath(os.path.dirname(__file__))
project_dir =os.path.dirname(basedir)


# Adding path to config
app.config['INITIAL_FILE_UPLOADS'] = os.path.join(basedir,'static','uploads')
app.config['EXISTNG_FILE'] = os.path.join(basedir,'static','original')
app.config['GENERATED_FILE'] = os.path.join(basedir,'static','generated') 

# Route to home page
@app.route("/", methods=["GET", "POST"])
def index():

    # Execute if request is get
    if request.method == "GET":
        return render_template("index.html")

    # Execute if reuqest is post
    if request.method == "POST":
        # Get uploaded image
        if file_upload not in request.files:
            return render_template('index.html',error='no file uploaded.')

        file_upload=request.files['file_upload']
        if file_upload.filename =='':
            return render_template('index.html',error='please enter your image')

        try:
            timestamp=int(time.time())


            # Resize and save the uploaded image
            upload_path=os.path.join(app.config['INITIAL_FILE_UPLOAD'],'imagr.jpg')
            uploaded_image_pil = Image.open(file_upload).convert('RGB').resize((250,160))
            uploaded_image_pil.save(upload_path)
            # Resize and save the original image to ensure both uploaded and original matches in size
            original_image = Image.open(os.path.join(app.config['EXISTNG_FILE'], 'image.jpg'))
            if not os.path.exists(original_path):
                sample_path=os.path.join(project_dir,'sample_data','original.jpg')
                if os.path.exists(sample_path):
                    Image.open(sample_path).convert('RGB').resize((250,160)).save(original_path)
                else:
                    uploaded_image_pil.save(original_gray)

            original_image_pil=Image.open(original_path).convert('RGB').resize((250,160))
            original_image_pil.save(original_path)    
            
            # Convert image into grayscale
            original_image = cv2.imread(original_path)
            uploaded_image = cv2.imread(uploaded_path)

            original_gray = cv2.cvtColor(original_image,cv2.COLOR_BGR2GRAY)
            uploaded_gray_gray = cv2.cvtColor(original_image,cv2.COLOR_BGR2GRAY)


            # Calculate structural similarity
            (score, diff) = structural_similarity(original_gray, uploaded_gray, full=True)
            diff = (diff * 255).astype("uint8")

            # Calculate threshold and contours
            thresh = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
            cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            cnts = imutils.grab_contours(cnts)

            # Draw contours on image
            for c in cnts:
                (x, y, w, h) = cv2.boundingRect(c)
                cv2.rectangle(original_image, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.rectangle(uploaded_image, (x, y), (x + w, y + h), (0, 0, 255), 2)

            # Save all output images (if required)
            cv2.imwrite(os.path.join(app.config['GENERATED_FILE'], 'image_original1.jpg'), original_image)
            cv2.imwrite(os.path.join(app.config['GENERATED_FILE'], 'image_uploaded1.jpg'), uploaded_image)
            cv2.imwrite(os.path.join(app.config['GENERATED_FILE'], 'image_diff1.jpg'), diff)
            cv2.imwrite(os.path.join(app.config['GENERATED_FILE'], 'image_thresh1.jpg'), thresh)

            pred_score=round(score *100 ,2)
            is_genuine =pred_score >=80.0 

            return render_template(
                'index.html'
                pred =f'{pred_score}%',
                pred_score=pred_score,
                is_genuine=is_genuine,
                show_result=True,
                timestamp=timestamp,
                orig_img='generated/image_original.jpg',
                upload_img='generated/image_uploaded.jpg',
                diff_img='generated/image_diff.jpg',
                thresh_img='generated/image_thresh.jpg'
            )      
        except Exception as e:
            return render_template('index.html',error=f'error processing image:{str(e)}')
# Main function
if __name__ == '__main__':
    app.run(debug=True)
