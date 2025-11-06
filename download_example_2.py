import openeo

connection = openeo.connect("openeofed.dataspace.copernicus.eu")
connection.authenticate_oidc()

datacube = connection.load_collection(
    "CGLS_SSM_V1_EUROPE",
    spatial_extent={"west": 30, "south": 41, "east": 31, "north": 40},
    temporal_extent = ["2024-02-01","2024-02-02"],
    bands=["ssm"]
)

datacube.download("test.tiff")

