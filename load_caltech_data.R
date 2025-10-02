# Load Caltech 36 Facebook Network from MAT file
library(R.matlab)
library(network)

cat('🎓 Loading Caltech 36 Facebook Network\n')
cat('=====================================\n\n')

# Load the MAT file
if (file.exists("Caltech36.mat")) {
  cat('📁 Found Caltech36.mat file\n')
  
  # Load MAT file
  mat_data <- readMat("Caltech36.mat")
  
  cat('📊 MAT file contents:\n')
  cat('Available variables:', names(mat_data), '\n\n')
  
  # Check what's in the MAT file
  for (var_name in names(mat_data)) {
    var_obj <- mat_data[[var_name]]
    cat(sprintf('  %s: %s\n', var_name, paste(class(var_obj), collapse=', ')))
    if (is.matrix(var_obj)) {
      cat(sprintf('    Dimensions: %s\n', paste(dim(var_obj), collapse=' x ')))
    }
  }
  
  # Try to extract network and attributes
  if ("A" %in% names(mat_data)) {
    # A is typically the adjacency matrix
    adj_matrix <- mat_data$A
    cat('\n🔗 Creating network from adjacency matrix A\n')
    cat('Matrix dimensions:', dim(adj_matrix), '\n')
    cat('Matrix type:', class(adj_matrix), '\n')
    
    # Convert sparse matrix to regular matrix if needed
    if (class(adj_matrix)[1] == "dgCMatrix") {
      cat('Converting sparse matrix to dense matrix\n')
      adj_matrix <- as.matrix(adj_matrix)
    }
    
    # Create network object
    g <- as.network(adj_matrix, directed = FALSE)
    cat('Network created:', network.size(g), 'nodes,', network.edgecount(g), 'edges\n')
    
    # Extract attributes from local.info matrix
    m <- mat_data  # Store the full MAT data
    
    # Extract local.info matrix (769 x 7)
    if ("local.info" %in% names(mat_data)) {
      Y <- mat_data$local.info
      if (is.list(Y)) Y <- Y[[1]]  # unwrap if needed
      
      cat('\n📋 Extracting attributes from local.info matrix:\n')
      cat(sprintf('  Matrix dimensions: %s\n', paste(dim(Y), collapse=' x ')))
      
      # Set column names for local.info
      colnames(Y) <- c("status", "gender", "major", "second_major", "dorm", "year", "high_school")
      
      # Extract each attribute
      n <- network.size(g)
      
      # Status (column 1)
      if (ncol(Y) >= 1) {
        status_vals <- as.vector(Y[,1])
        if (length(status_vals) == n) {
          set.vertex.attribute(g, "status", status_vals)
          cat(sprintf('  ✅ status: %d unique values\n', length(unique(status_vals))))
        }
      }
      
      # Gender (column 2)
      if (ncol(Y) >= 2) {
        gender_vals <- as.vector(Y[,2])
        if (length(gender_vals) == n) {
          set.vertex.attribute(g, "gender", gender_vals)
          cat(sprintf('  ✅ gender: %d unique values\n', length(unique(gender_vals))))
        }
      }
      
      # Major (column 3)
      if (ncol(Y) >= 3) {
        major_vals <- as.vector(Y[,3])
        if (length(major_vals) == n) {
          set.vertex.attribute(g, "major", major_vals)
          cat(sprintf('  ✅ major: %d unique values\n', length(unique(major_vals))))
        }
      }
      
      # Second major (column 4)
      if (ncol(Y) >= 4) {
        second_major_vals <- as.vector(Y[,4])
        if (length(second_major_vals) == n) {
          set.vertex.attribute(g, "second_major", second_major_vals)
          cat(sprintf('  ✅ second_major: %d unique values\n', length(unique(second_major_vals))))
        }
      }
      
      # Dorm (column 5)
      if (ncol(Y) >= 5) {
        dorm_vals <- as.vector(Y[,5])
        if (length(dorm_vals) == n) {
          set.vertex.attribute(g, "dorm", dorm_vals)
          cat(sprintf('  ✅ dorm: %d unique values\n', length(unique(dorm_vals))))
        }
      }
      
      # Year (column 6)
      if (ncol(Y) >= 6) {
        year_vals <- as.vector(Y[,6])
        if (length(year_vals) == n) {
          set.vertex.attribute(g, "year", year_vals)
          cat(sprintf('  ✅ year: %d unique values\n', length(unique(year_vals))))
        }
      }
      
      # High school (column 7)
      if (ncol(Y) >= 7) {
        high_school_vals <- as.vector(Y[,7])
        if (length(high_school_vals) == n) {
          set.vertex.attribute(g, "high_school", high_school_vals)
          cat(sprintf('  ✅ high_school: %d unique values\n', length(unique(high_school_vals))))
        }
      }
      
      # Show attribute summary
      cat('\n📊 Attribute Summary:\n')
      cat(sprintf('  Status: %s\n', paste(unique(Y[,1]), collapse=', ')))
      cat(sprintf('  Gender: %s\n', paste(unique(Y[,2]), collapse=', ')))
      cat(sprintf('  Year range: %.0f - %.0f\n', min(Y[,6], na.rm=TRUE), max(Y[,6], na.rm=TRUE)))
      cat(sprintf('  Unique dorms: %d\n', length(unique(Y[,5]))))
      cat(sprintf('  Unique high schools: %d\n', length(unique(Y[,7]))))
      
    } else {
      cat('  ⚠️  No local.info matrix found\n')
    }
    
    # Check what attributes we have
    final_attrs <- list.vertex.attributes(g)
    final_attrs <- final_attrs[!final_attrs %in% c("na", "vertex.names")]
    
    cat('\n📊 Final network attributes:\n')
    for (attr_name in final_attrs) {
      attr_values <- get.vertex.attribute(g, attr_name)
      cat(sprintf('  %s: %d values, type: %s\n', 
                  attr_name, length(attr_values), class(attr_values)[1]))
    }
    
    # Store in global environment for benchmark_datasets.R
    assign("g", g, envir = .GlobalEnv)
    assign("m", m, envir = .GlobalEnv)
    
    cat('\n✅ Caltech 36 data loaded successfully!\n')
    cat('Network object "g" and MAT data "m" are now available\n')
    
  } else {
    cat('❌ No adjacency matrix "A" found in MAT file\n')
    cat('Available variables:', names(mat_data), '\n')
  }
  
} else {
  cat('❌ Caltech36.mat file not found\n')
  cat('Please ensure the file is in the current directory\n')
}

cat('\n🎯 Ready for benchmark testing!\n')
