# pip install azure-cognitiveservices-vision-customvision msrest

from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from azure.cognitiveservices.vision.customvision.prediction import CustomVisionPredictionClient
from azure.cognitiveservices.vision.customvision.training.models import ImageFileCreateBatch, ImageFileCreateEntry
from msrest.authentication import ApiKeyCredentials
import os, time, uuid

# ── Credentials from environment variables ────────────────────────────────────
# Training resource  →  "Custom Vision" in your portal
TRAINING_ENDPOINT      = ""      
training_key           = ""

# Prediction resource  →  "Custom Vision Prediction" in your portal
PREDICTION_ENDPOINT    = ""     
prediction_key         = ""
prediction_resource_id = ""  

publish_iteration_name = "classifyModeltdai"



# ── Clients — each pointed at its own separate Azure resource ─────────────────
training_credentials   = ApiKeyCredentials(in_headers={"Training-key": training_key})
prediction_credentials = ApiKeyCredentials(in_headers={"Prediction-key": prediction_key})

with CustomVisionTrainingClient(TRAINING_ENDPOINT, training_credentials) as trainer, \
     CustomVisionPredictionClient(PREDICTION_ENDPOINT, prediction_credentials) as predictor:

    # ── Clean up existing projects ────────────────────────────────────────────
    for project in trainer.get_projects():
        for iteration in trainer.get_iterations(project.id):
            if iteration.publish_name:          # only unpublish if currently published
                trainer.unpublish_iteration(project.id, iteration.id)
        trainer.delete_project(project.id)
        print(f"Deleted project: {project.name}")

    # ── Create a new project ──────────────────────────────────────────────────
    print("Creating project...")
    project_name = str(uuid.uuid4())
    project = trainer.create_project(project_name)

    # ── Create tags ───────────────────────────────────────────────────────────
    hemlock_tag = trainer.create_tag(project.id, "Hemlock")
    cherry_tag  = trainer.create_tag(project.id, "Japanese Cherry")

    # ── Upload images ─────────────────────────────────────────────────────────
    base_image_location = os.path.join(os.path.dirname(__file__), "Images")
    print("Adding images...")

    image_list = []

    for image_num in range(1, 11):
        file_name = f"hemlock_{image_num}.jpg"
        with open(os.path.join(base_image_location, "Hemlock", file_name), "rb") as f:
            image_list.append(
                ImageFileCreateEntry(name=file_name, contents=f.read(), tag_ids=[hemlock_tag.id])
            )

    for image_num in range(1, 11):
        file_name = f"japanese_cherry_{image_num}.jpg"
        with open(os.path.join(base_image_location, "Japanese_Cherry", file_name), "rb") as f:
            image_list.append(
                ImageFileCreateEntry(name=file_name, contents=f.read(), tag_ids=[cherry_tag.id])
            )

    upload_result = trainer.create_images_from_files(
        project.id, ImageFileCreateBatch(images=image_list)
    )
    if not upload_result.is_batch_successful:
        print("Image batch upload failed.")
        for image in upload_result.images:
            print(f"  Image status: {image.status}")
        raise SystemExit(1)

    # ── Train ─────────────────────────────────────────────────────────────────
    print("Training...")
    iteration = trainer.train_project(project.id)
    while iteration.status != "Completed":
        iteration = trainer.get_iteration(project.id, iteration.id)
        print(f"  Training status: {iteration.status} — waiting 10 s...")
        time.sleep(10)

    # ── Publish iteration to the prediction resource ──────────────────────────
    trainer.publish_iteration(project.id, iteration.id, publish_iteration_name, prediction_resource_id)
    print("Iteration published. Running test prediction...")

    # ── Predict (uses the separate Prediction resource endpoint) ──────────────
    test_image_path = os.path.join(base_image_location, "Test", "test_image.jpg")
    with open(test_image_path, "rb") as image_contents:
        results = predictor.classify_image(project.id, publish_iteration_name, image_contents.read())

    for prediction in results.predictions:
        print(f"  {prediction.tag_name}: {prediction.probability * 100:.2f}%")