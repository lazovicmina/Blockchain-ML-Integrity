from flask import Blueprint, render_template, request
import os
from database.database import (
    get_all_blocks,
    save_block,
    get_block_by_dataset
)                                        # dodato

from config import UPLOAD_FOLDER
from services.hash_service import generate_hash
from models.blockchain import Blockchain

main = Blueprint("main", __name__)

# Kreiranje blockchain objekta
blockchain = Blockchain()


@main.route("/")
def home():

    blocks = get_all_blocks()

    blockchain_status = blockchain.is_chain_valid()

    return render_template(
        "index.html",
        total_blocks=len(blocks),
        blockchain_status=blockchain_status
    )


@main.route("/upload", methods=["POST"])
def upload():

    file = request.files.get("dataset")

    if file is None or file.filename == "":
        return "Please select a CSV file."

    # Putanja gde će se fajl sačuvati
    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    # Čuvanje fajla
    file.save(file_path)

    # Generisanje SHA-256 hash-a
    dataset_hash = generate_hash(file_path)

    # Dodavanje novog bloka u blockchain
    blockchain.add_block(
        file.filename,
        dataset_hash
    )

    # Uzimanje poslednjeg dodatog bloka
    latest_block = blockchain.get_latest_block()
    save_block(latest_block)

    # Prikaz dashboard stranice
    return render_template(
        "dashboard.html",
        filename=file.filename,
        dataset_hash=dataset_hash,
        block=latest_block
    )


@main.route("/history")  # nova ruta
def history():

    blocks = get_all_blocks()

    return render_template(
        "history.html",
        blocks=blocks
    )


@main.route("/verify")
def verify_page():

    return render_template("verify.html")


@main.route("/verify", methods=["POST"])
def verify_dataset():

    file = request.files.get("dataset")

    if file is None or file.filename == "":
        return "Please select a dataset."

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(file_path)

    current_hash = generate_hash(file_path)

    block = get_block_by_dataset(file.filename)

    if block is None:

        status = "NOT REGISTERED"

    elif current_hash == block["dataset_hash"]:

        status = "VALID"

    else:

        status = "MODIFIED"

    return render_template(
        "verify_result.html",
        filename=file.filename,
        current_hash=current_hash,
        stored_hash=block["dataset_hash"] if block else "-",
        status=status
    )
