from unstructured.partition.pdf import partition_pdf

def load_pdf(path):
    return partition_pdf(
        filename=path,
        extract_images_in_pdf=True,
        infer_table_structure=True,
        chunking_strategy="by_title",
        max_characters=4000,
        new_after_n_chars=3800
    )
