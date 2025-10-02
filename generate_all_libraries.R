#!/usr/bin/env Rscript
# Generate ERGM Term Libraries for All 9 Active Networks
# Run this script after setting OPENROUTER_API_KEY environment variable

# Load required libraries
library(reticulate)
source('r_python_interface_clean.R')

# Set up Python interface
cat('🔧 Setting up Python interface...\n')
setup_result <- setup_python_interface_clean()
if (!setup_result) {
  stop('Failed to setup Python interface. Make sure OPENROUTER_API_KEY is set.')
}

# Define all 9 networks with their descriptions and attributes
networks <- list(
  list(
    name = 'caltech_36',
    description = 'undirected university friendship network, 769 students at Caltech',
    attributes = 'status (4 categories), gender (3 categories), major (31 categories), second_major (36 categories), dorm (9 categories), year (18 categories), high_school (501 categories)'
  ),
  list(
    name = 'lazega',
    description = 'directed organizational professional network, 71 lawyers in corporate law firm',
    attributes = 'age (33 unique values), gender (man/woman), office (Boston/Hartford/Providence), practice (litigation/corporate), school (Harvard/Yale/other/UConnecticut), seniority (71 unique values), status (partner/associate), yrs_frm (27 unique values)'
  ),
  list(
    name = 'krackhardt',
    description = 'directed small organizational hierarchy network, 21 managers in high-tech company',
    attributes = 'Age (16 unique values), Department (5 unique values), Level (3 unique values), Tenure (21 unique values), x (21 unique values), y (21 unique values)'
  ),
  list(
    name = 'glasgow_s50',
    description = 'directed school classroom friendship network, 50 students in Glasgow',
    attributes = 'alcohol (5 categories), drugs (3 categories), smoking (5 categories), sport (3 categories)'
  ),
  list(
    name = 'enron_emails',
    description = 'directed corporate email communication network, 184 employees at Enron',
    attributes = 'dept (31 departments), email_id (184 unique identifiers), person_name (126 unique names), role (10 roles: Employee, Vice President, etc.)'
  ),
  list(
    name = 'faux_mesa',
    description = 'undirected synthetic school friendship network, 205 high school students',
    attributes = 'Grade (6 categories), Race (Hisp/NatAm/White/Other/Black), Sex (F/M)'
  ),
  list(
    name = 'faux_dixon',
    description = 'undirected synthetic school friendship network, 248 high school students',
    attributes = 'grade (6 categories), race (W/B/O/H), sex (2 categories)'
  ),
  list(
    name = 'faux_magnolia',
    description = 'undirected large synthetic school friendship network, 1461 high school students',
    attributes = 'Grade (6 categories), Race (Black/Hisp/White/etc.), Sex (F/M)'
  ),
  list(
    name = 'florentine',
    description = 'undirected historical elite social network, 16 Renaissance families in Florence',
    attributes = 'priorates (10 unique values), totalties (12 unique values), wealth (14 unique values)'
  )
)

cat('🚀 GENERATING ERGM TERM LIBRARIES FOR ALL NETWORKS\n')
cat('================================================\n\n')

# Generate libraries for each network
libraries <- list()
successful <- 0
failed <- 0

for (i in 1:length(networks)) {
  network <- networks[[i]]
  cat(sprintf('📚 Generating library for %s...\n', toupper(network$name)))
  
  tryCatch({
    library_result <- generate_llm_library_clean(
      model = 'openai/gpt-4o-mini',
      network_description = network$description,
      node_attributes = network$attributes
    )
    
    if (library_result$success) {
      cat(sprintf('✅ %s: Library generated successfully\n', network$name))
      libraries[[network$name]] <- library_result
      successful <- successful + 1
      
      # Show first few terms
      terms <- strsplit(library_result$content, ',')[[1]]
      terms <- trimws(terms)
      cat(sprintf('   First 5 terms: %s\n', paste(head(terms, 5), collapse=', ')))
      cat(sprintf('   Total terms: %d\n', length(terms)))
    } else {
      cat(sprintf('❌ %s: Failed - %s\n', network$name, library_result$error))
      failed <- failed + 1
    }
  }, error = function(e) {
    cat(sprintf('❌ %s: Error - %s\n', network$name, e$message))
    failed <- failed + 1
  })
  
  cat('\n')
}

cat('📊 LIBRARY GENERATION SUMMARY\n')
cat('============================\n')
cat(sprintf('Total networks: %d\n', length(networks)))
cat(sprintf('Successful: %d\n', successful))
cat(sprintf('Failed: %d\n', failed))

# Save results
if (length(libraries) > 0) {
  saveRDS(libraries, 'ergm_libraries_all_networks.rds')
  cat('\n💾 Libraries saved to: ergm_libraries_all_networks.rds\n')
  
  # Also save as individual files
  for (network_name in names(libraries)) {
    filename <- sprintf('ergm_library_%s.rds', network_name)
    saveRDS(libraries[[network_name]], filename)
    cat(sprintf('💾 %s saved to: %s\n', network_name, filename))
  }
} else {
  cat('\n❌ No libraries were generated successfully\n')
}

cat('\n🎯 Next steps:\n')
cat('1. Check individual library files for each network\n')
cat('2. Use libraries in M4-M7 methods for ERGM fitting\n')
cat('3. Compare performance across networks and methods\n')
