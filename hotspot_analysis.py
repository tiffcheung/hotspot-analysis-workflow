import arcpy
arcpy.ImportToolbox(r"@\Spatial Statistics Tools.tbx")
arcpy.stats.HotSpots(
    Input_Feature_Class="input_Spatial_Join",
    Input_Field="Join_Count",
    Output_Feature_Class=r"hotspots_output",
    Conceptualization_of_Spatial_Relationships="FIXED_DISTANCE_BAND",
    Distance_Method="EUCLIDEAN_DISTANCE",
    Standardization="ROW",
    Distance_Band_or_Threshold_Distance=20,
    Self_Potential_Field=None,
    Weights_Matrix_File=None,
    Apply_False_Discovery_Rate__FDR__Correction="APPLY_FDR",
    number_of_neighbors=None
)
