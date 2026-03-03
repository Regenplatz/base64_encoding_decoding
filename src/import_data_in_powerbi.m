let
	// base64 string
	s_base64 = "i4421FHyTs0sSlTSMTKL1Yk20lHyTSwpSc1X0jE2AvKNdZQ8U0CSlrGxAA=="

	source = Table.FromRows(	
		// decompress deflated base 64 string and decode
		Json.Document(
			Binary.Decompress(
				Binary.FromText(
					s_base64,
					BinaryEncoding.Base64
				),
				Compression.Deflate				
			)
		),		
		// set up table headers
		let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [
			id_ = _t,
			name = _t,
			age = _t
		]	
	),
	
	// change data types of columns
	changed_types = Table.TransformColumnTypes(source, {
		{"id_", Int64.Type},
		{"age", Int64.Type}
	})

in
	changed_types