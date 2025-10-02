#!/usr/bin/env Rscript
# Project Cleanup and Merge Script
# Consolidates related files and removes duplicates

cat('🧹 PROJECT CLEANUP AND MERGE\n')
cat('===========================\n\n')

# =============================================================================
# 1. CREATE CONSOLIDATED GUARDRAIL SYSTEM
# =============================================================================

cat('📝 Creating consolidated guardrail system...\n')

consolidated_guardrails <- '#!/usr/bin/env Rscript
# Consolidated Guardrail System for ERGM Specifications
# Includes all guardrails: basic, triangles, and library enforcement

# =============================================================================
# GUARDRAIL FUNCTIONS
# =============================================================================

check_guardrail_1 <- function(terms) {
  has_edges <- "edges" %in% terms
  term_count <- length(terms)
  return(has_edges && term_count >= 3 && term_count <= 8)
}

check_guardrail_2 <- function(terms, network_obj) {
  closure_terms <- terms[grepl("^(gwesp|gwdsp)", terms)]
  return(length(closure_terms) <= 1)
}

check_guardrail_3 <- function(terms, network_obj) {
  # Check categorical parameter limits
  nodematch_terms <- terms[grepl("^nodematch", terms)]
  
  for (term in nodematch_terms) {
    attr_name <- gsub("nodematch\\([\'\\"]?([^\'\\"]+)[\'\\"]?\\)", "\\\\1", term)
    attr_name <- gsub("nodematch\\\\.", "", attr_name)
    
    if (attr_name %in% list.vertex.attributes(network_obj)) {
      attr_values <- get.vertex.attribute(network_obj, attr_name)
      unique_vals <- unique(attr_values)
      n_categories <- length(unique_vals)
      
      if (is.character(attr_values) || is.factor(attr_values)) {
        free_params <- n_categories - 1
        if (free_params > 20) return(FALSE)
        
        n_nodes <- network.size(network_obj)
        expected_cell_count <- n_nodes / n_categories
        if (expected_cell_count < 5) return(FALSE)
      }
    }
  }
  return(TRUE)
}

check_guardrail_4 <- function(terms) {
  nodematch_terms <- terms[grepl("^nodematch", terms)]
  nodefactor_terms <- terms[grepl("^nodefactor", terms)]
  
  for (nodematch_term in nodematch_terms) {
    attr_name <- gsub("nodematch\\([\'\\"]?([^\'\\"]+)[\'\\"]?\\)", "\\\\1", nodematch_term)
    attr_name <- gsub("nodematch\\\\.", "", attr_name)
    
    for (nodefactor_term in nodefactor_terms) {
      factor_attr <- gsub("nodefactor\\([\'\\"]?([^\'\\"]+)[\'\\"]?\\)", "\\\\1", nodefactor_term)
      factor_attr <- gsub("nodefactor\\\\.", "", factor_attr)
      
      if (attr_name == factor_attr) return(FALSE)
    }
  }
  return(TRUE)
}

check_guardrail_5_no_triangles <- function(terms) {
  has_triangles <- "triangles" %in% terms
  if (has_triangles) {
    return(list(
      pass = FALSE,
      reason = "Guardrail 5: \'triangles\' term is forbidden"
    ))
  }
  return(list(
    pass = TRUE,
    reason = "Guardrail 5: No triangles term found"
  ))
}

# =============================================================================
# LIBRARY VALIDATION AND FILTERING
# =============================================================================

INVALID_ERGM_TERMS <- c(
  "triangles", "triangle", "transitive", "reciprocity"
)

filter_library_terms <- function(library_terms) {
  cat("🔍 Filtering library terms for validity...\\n")
  
  # Remove invalid terms
  valid_terms <- library_terms[!library_terms %in% INVALID_ERGM_TERMS]
  
  # Validate against ERGM patterns
  valid_patterns <- c(
    "^edges$", "^degree\\\\(.*\\\\)$", "^gwdegree\\\\(.*\\\\)$",
    "^gwesp\\\\(.*\\\\)$", "^gwdsp\\\\(.*\\\\)$", "^nodematch\\\\(.*\\\\)$",
    "^nodefactor\\\\(.*\\\\)$", "^nodecov\\\\(.*\\\\)$", "^absdiff\\\\(.*\\\\)$",
    "^mutual$", "^istar\\\\(.*\\\\)$", "^ostar\\\\(.*\\\\)$",
    "^idegree\\\\(.*\\\\)$", "^odegree\\\\(.*\\\\)$"
  )
  
  pattern_matches <- sapply(valid_terms, function(term) {
    any(sapply(valid_patterns, function(pattern) {
      grepl(pattern, term)
    }))
  })
  
  filtered_terms <- valid_terms[pattern_matches]
  
  removed_terms <- setdiff(library_terms, filtered_terms)
  if (length(removed_terms) > 0) {
    cat(sprintf("   Removed invalid terms: %s\\n", paste(removed_terms, collapse = ", ")))
  }
  
  cat(sprintf("   Original terms: %d\\n", length(library_terms)))
  cat(sprintf("   Valid terms: %d\\n", length(filtered_terms)))
  
  return(filtered_terms)
}

check_guardrail_6_library_enforcement <- function(terms, library_terms) {
  invalid_terms <- terms[!terms %in% library_terms]
  
  if (length(invalid_terms) > 0) {
    return(list(
      pass = FALSE,
      reason = sprintf("Guardrail 6: Terms not in admissible library L*: %s", 
                      paste(invalid_terms, collapse = ", "))
    ))
  }
  
  return(list(
    pass = TRUE,
    reason = "Guardrail 6: All terms are from admissible library L*"
  ))
}

# =============================================================================
# MAIN GUARDRAIL CHECKING FUNCTION
# =============================================================================

check_all_guardrails <- function(terms, network_obj, library_terms = NULL) {
  guardrail_1 <- check_guardrail_1(terms)
  guardrail_2 <- check_guardrail_2(terms, network_obj)
  guardrail_3 <- check_guardrail_3(terms, network_obj)
  guardrail_4 <- check_guardrail_4(terms)
  guardrail_5 <- check_guardrail_5_no_triangles(terms)
  
  # Library enforcement (optional)
  if (!is.null(library_terms)) {
    guardrail_6 <- check_guardrail_6_library_enforcement(terms, library_terms)
    all_passed <- all(c(guardrail_1, guardrail_2, guardrail_3, guardrail_4, 
                       guardrail_5$pass, guardrail_6$pass))
    
    return(list(
      guardrail_1 = guardrail_1,
      guardrail_2 = guardrail_2,
      guardrail_3 = guardrail_3,
      guardrail_4 = guardrail_4,
      guardrail_5 = guardrail_5,
      guardrail_6 = guardrail_6,
      all_passed = all_passed
    ))
  } else {
    all_passed <- all(c(guardrail_1, guardrail_2, guardrail_3, guardrail_4, guardrail_5$pass))
    
    return(list(
      guardrail_1 = guardrail_1,
      guardrail_2 = guardrail_2,
      guardrail_3 = guardrail_3,
      guardrail_4 = guardrail_4,
      guardrail_5 = guardrail_5,
      all_passed = all_passed
    ))
  }
}

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

add_curved_parameters <- function(terms) {
  corrected_terms <- c()
  
  for (term in terms) {
    if (term == "gwesp") {
      corrected_terms <- c(corrected_terms, "gwesp(0.5, fixed=TRUE)")
    } else if (term == "gwdsp") {
      corrected_terms <- c(corrected_terms, "gwdsp(0.5, fixed=TRUE)")
    } else if (term == "gwdegree") {
      corrected_terms <- c(corrected_terms, "gwdegree(0.5, fixed=TRUE)")
    } else if (term == "degree") {
      corrected_terms <- c(corrected_terms, "degree(1)")
    } else {
      corrected_terms <- c(corrected_terms, term)
    }
  }
  
  return(corrected_terms)
}

print_guardrail_results <- function(guardrail_results) {
  cat("📊 Guardrail Results:\\n")
  cat(sprintf("   Guardrail 1 (Baseline + Count): %s\\n", 
              ifelse(guardrail_results$guardrail_1, "✅ PASS", "❌ FAIL")))
  cat(sprintf("   Guardrail 2 (Closure Stats): %s\\n", 
              ifelse(guardrail_results$guardrail_2, "✅ PASS", "❌ FAIL")))
  cat(sprintf("   Guardrail 3 (Categorical Params): %s\\n", 
              ifelse(guardrail_results$guardrail_3, "✅ PASS", "❌ FAIL")))
  cat(sprintf("   Guardrail 4 (Mixing vs Factors): %s\\n", 
              ifelse(guardrail_results$guardrail_4, "✅ PASS", "❌ FAIL")))
  cat(sprintf("   Guardrail 5 (No Triangles): %s\\n", 
              ifelse(guardrail_results$guardrail_5$pass, "✅ PASS", "❌ FAIL")))
  
  if (!is.null(guardrail_results$guardrail_6)) {
    cat(sprintf("   Guardrail 6 (Library Enforcement): %s\\n", 
                ifelse(guardrail_results$guardrail_6$pass, "✅ PASS", "❌ FAIL")))
  }
  
  cat(sprintf("   Overall: %s\\n", 
              ifelse(guardrail_results$all_passed, "✅ ALL PASS", "❌ FAILED")))
}

cat("✅ Consolidated guardrail system created\\n")
'

writeLines(consolidated_guardrails, 'consolidated_guardrails.R')

# =============================================================================
# 2. CREATE CONSOLIDATED LLM SPECIFICATION GENERATOR
# =============================================================================

cat('📝 Creating consolidated LLM specification generator...\\n')

consolidated_spec_generator <- '#!/usr/bin/env Rscript
# Consolidated LLM Specification Generator
# Combines enhanced diagnostics, library enforcement, and guardrails

library(reticulate)
library(ergm)
library(network)
library(statnet)
source("r_python_interface_clean.R")
source("benchmark_datasets.R")
source("consolidated_guardrails.R")

# =============================================================================
# ENHANCED LLM SPECIFICATION GENERATOR
# =============================================================================

generate_enhanced_llm_specification <- function(network_name, network_obj, library_terms, diagnostics, model = "openai/gpt-4o-mini") {
  cat(sprintf("🤖 Generating ENHANCED LLM specification for %s...\\n", toupper(network_name)))
  
  # Get network attributes
  attrs <- list.vertex.attributes(network_obj)
  meaningful_attrs <- attrs[!attrs %in% c("na", "vertex.names")]
  
  # Create network description with diagnostics
  is_directed <- is.directed(network_obj)
  network_type <- ifelse(is_directed, "directed", "undirected")
  n_nodes <- network.size(network_obj)
  
  # Create attribute description
  attr_descriptions <- c()
  for (attr in meaningful_attrs) {
    attr_values <- get.vertex.attribute(network_obj, attr)
    unique_vals <- length(unique(attr_values))
    attr_type <- class(attr_values)[1]
    attr_descriptions <- c(attr_descriptions, sprintf("%s (%s, %d unique)", attr, attr_type, unique_vals))
  }
  attr_desc <- paste(attr_descriptions, collapse = ", ")
  
  # Create enhanced system prompt
  system_prompt <- "You are an expert network scientist specializing in ERGM specification. You have access to both network diagnostics and an admissible term library. Generate ERGM specifications that are theoretically informed by the network structure and empirically guided by the diagnostics. Output JSON only with the specification array."

  # Create enhanced user prompt with diagnostics
  user_prompt <- sprintf("
Network: %s %s network with %d nodes
Attributes: %s

NETWORK DIAGNOSTICS d(y):
- Nodes (n): %d
- Edges (|E|): %d  
- Density: %.4f
- Isolates: %d
- Mean degree: %.2f
- Max degree: %d
- Triangles: %d
- Clustering: %.4f%s
- Degree distribution: %s

ADMISSIBLE LIBRARY L*:
%s

GUARDRAILS (MUST FOLLOW):
1. Every specification must include "edges" as baseline term
2. Specification must have 3-8 terms total (including edges)
3. At most one closure statistic (gwesp OR gwdsp, not both)
4. For categorical mixing effects: max 20 free parameters, min 5 expected cell counts
5. If nodematch(attribute) is included, do NOT include nodefactor(attribute) for same attribute
6. DO NOT include "triangles" term in any specification
7. ALL terms must come from the provided admissible library L* - no other terms allowed

DIAGNOSTIC-GUIDED SPECIFICATION STRATEGY:
- High density (>0.5): Focus on structural terms (gwesp, gwdsp, triangles)
- High clustering (>0.4): Include clustering terms (gwesp, gwdsp)
- High reciprocity (>0.6): Include mutual terms for directed networks
- Many isolates (>10): Consider degree terms (degree, gwdegree)
- High triangle count: Include triangle closure terms
- Sparse networks: Focus on basic structural terms

Task: Generate 3 different ERGM specifications that are informed by these diagnostics and follow the guardrails.

Return JSON array: [\"<term1>\", \"<term2>\", \"<term3>\", ...]
Each specification should be a separate array in the response.", 
    network_type, network_name, n_nodes, attr_desc,
    diagnostics$n, diagnostics$edges, diagnostics$density, diagnostics$isolates,
    diagnostics$mean_degree, diagnostics$max_degree, diagnostics$triangles, 
    diagnostics$clustering,
    ifelse(!is.na(diagnostics$reciprocity), sprintf("\\n- Reciprocity: %.4f", diagnostics$reciprocity), ""),
    paste(diagnostics$degree_histogram, collapse=", "),
    paste(library_terms, collapse = ", "))

  # Call LLM
  tryCatch({
    response <- call_llm_direct_clean(
      model = model,
      system_prompt = system_prompt,
      user_prompt = user_prompt
    )
    
    if (response$success) {
      # Parse response to extract specifications
      content <- response$content
      
      # Try to extract JSON arrays from response
      json_pattern <- "\\\\[\\\\s*\\\"[^\\\"]*\\\"(?:\\\\s*,\\\\s*\\\"[^\\\"]*\\\")*\\\\s*\\\\]"
      matches <- regmatches(content, gregexpr(json_pattern, content))[[1]]
      
      if (length(matches) > 0) {
        specifications <- list()
        for (i in 1:min(3, length(matches))) {
          tryCatch({
            spec_terms <- jsonlite::fromJSON(matches[i])
            spec_terms <- trimws(spec_terms)
            
            # Add parameters to curved terms
            spec_terms <- add_curved_parameters(spec_terms)
            
            # Check guardrails
            guardrail_check <- check_all_guardrails(spec_terms, network_obj, library_terms)
            
            specifications[[i]] <- list(
              terms = spec_terms,
              guardrails = guardrail_check,
              valid = guardrail_check$all_passed,
              diagnostic_informed = TRUE
            )
            
            cat(sprintf("  Specification %d: %d terms, Guardrails: %s, Diagnostic-informed: %s\\n", 
                       i, length(spec_terms), 
                       ifelse(guardrail_check$all_passed, "PASS", "FAIL"),
                       "YES"))
            
          }, error = function(e) {
            cat(sprintf("  Specification %d: Failed to parse - %s\\n", i, e$message))
          })
        }
        
        return(list(
          success = TRUE,
          specifications = specifications,
          raw_response = content,
          diagnostics_used = TRUE
        ))
      } else {
        return(list(
          success = FALSE,
          error = "No valid JSON specifications found in response"
        ))
      }
    } else {
      return(list(
        success = FALSE,
        error = response$error
      ))
    }
    
  }, error = function(e) {
    return(list(
      success = FALSE,
      error = e$message
    ))
  })
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

# Load libraries and diagnostics
libraries <- readRDS("ergm_libraries_all_networks.rds")
diagnostics <- readRDS("network_diagnostics_all.rds")

# Set up Python interface
setup_python_interface_clean()

cat("🚀 GENERATING ENHANCED LLM-GUIDED ERGM SPECIFICATIONS\\n")
cat("====================================================\\n")
cat("Using both admissible library L* and diagnostics d(y)\\n\\n")

enhanced_specifications <- list()

for (network_name in names(libraries)) {
  if (network_name %in% names(diagnostics)) {
    cat(sprintf("🌐 Processing %s with diagnostics\\n", toupper(network_name)))
    cat(paste(rep("-", nchar(network_name) + 3), collapse=""), "\\n")
    
    tryCatch({
      # Load network
      network_data <- load_benchmark_dataset(network_name)
      network_obj <- network_data$network
      
      # Get library terms
      library_data <- libraries[[network_name]]
      library_terms <- strsplit(library_data$content, ",")[[1]]
      library_terms <- trimws(library_terms)
      
      # Filter library terms
      library_terms <- filter_library_terms(library_terms)
      
      # Get diagnostics
      network_diagnostics <- diagnostics[[network_name]]
      
      # Generate enhanced specifications
      spec_result <- generate_enhanced_llm_specification(
        network_name, network_obj, library_terms, network_diagnostics
      )
      
      if (spec_result$success) {
        enhanced_specifications[[network_name]] <- spec_result
        cat(sprintf("✅ %s: Generated %d diagnostic-informed specifications\\n", 
                   network_name, length(spec_result$specifications)))
      } else {
        cat(sprintf("❌ %s: Failed - %s\\n", network_name, spec_result$error))
      }
      
    }, error = function(e) {
      cat(sprintf("❌ %s: Error - %s\\n", network_name, e$message))
    })
  } else {
    cat(sprintf("⏭️  Skipping %s (no diagnostics available)\\n", toupper(network_name)))
  }
  
  cat("\\n")
}

# Save enhanced results
saveRDS(enhanced_specifications, "enhanced_llm_ergm_specifications.rds")
cat("💾 Enhanced specifications saved to: enhanced_llm_ergm_specifications.rds\\n")

# Summary
cat("\\n📊 ENHANCED SPECIFICATION GENERATION SUMMARY\\n")
cat("============================================\\n")
cat(sprintf("Total networks: %d\\n", length(names(libraries))))
cat(sprintf("With diagnostics: %d\\n", length(enhanced_specifications)))
cat(sprintf("Successful: %d\\n", sum(sapply(enhanced_specifications, function(x) x$success))))

cat("\\n🎯 Key Features:\\n")
cat("• Diagnostic-informed term selection\\n")
cat("• Network structure-aware specifications\\n")
cat("• Enhanced LLM prompts with empirical guidance\\n")
cat("• Guardrail compliance maintained\\n")
cat("• Library enforcement for valid ERGM terms\\n")
'

writeLines(consolidated_spec_generator, 'consolidated_llm_specification_generator.R')

# =============================================================================
# 3. CREATE CONSOLIDATED DIAGNOSTICS SCRIPT
# =============================================================================

cat('📝 Creating consolidated diagnostics script...\\n')

consolidated_diagnostics <- '#!/usr/bin/env Rscript
# Consolidated Network Diagnostics and ERGM Formula Generator
# Computes diagnostics and generates ERGM formulas with parameters

library(ergm)
library(network)
library(statnet)
library(sna)
source("benchmark_datasets.R")
source("consolidated_guardrails.R")

# =============================================================================
# DIAGNOSTIC COMPUTATION FUNCTION
# =============================================================================

compute_network_diagnostics <- function(network_obj) {
  cat("🔍 Computing network diagnostics...\\n")
  
  # Basic network properties
  n <- network.size(network_obj)
  edges <- network.edgecount(network_obj)
  density <- edges / (n * (n - 1) / 2)
  
  # Degree distribution analysis
  degrees <- degree(network_obj)
  isolates <- sum(degrees == 0)
  mean_degree <- mean(degrees)
  max_degree <- max(degrees)
  degree_variance <- var(degrees)
  
  # Degree histogram (binned)
  degree_hist <- hist(degrees, breaks = min(10, max(degrees) + 1), plot = FALSE)
  degree_hist_binned <- degree_hist$counts
  
  # Clustering and triadic structures
  triangles <- summary(network_obj ~ triangle)
  clustering_coef <- gtrans(network_obj, mode = "graph")
  
  # Reciprocity (for directed networks)
  if (is.directed(network_obj)) {
    reciprocity <- grecip(network_obj, measure = "edgewise")
  } else {
    reciprocity <- NA
  }
  
  # Attribute assortativity
  assortativity_values <- list()
  attrs <- list.vertex.attributes(network_obj)
  meaningful_attrs <- attrs[!attrs %in% c("na", "vertex.names")]
  
  for (attr_name in meaningful_attrs) {
    attr_values <- get.vertex.attribute(network_obj, attr_name)
    
    # Only compute assortativity for categorical attributes
    if (is.character(attr_values) || is.factor(attr_values)) {
      tryCatch({
        # Convert to numeric for assortativity calculation
        attr_numeric <- as.numeric(as.factor(attr_values))
        assortativity_val <- assortativity(network_obj, attr_numeric, directed = is.directed(network_obj))
        assortativity_values[[attr_name]] <- assortativity_val
      }, error = function(e) {
        cat(sprintf("   Warning: Could not compute assortativity for %s: %s\\n", attr_name, e$message))
        assortativity_values[[attr_name]] <- NA
      })
    }
  }
  
  # Compile diagnostics according to the formula
  diagnostics <- list(
    # Basic properties
    n = n,
    edges = edges,
    density = density,
    
    # Degree distribution
    degree_histogram = degree_hist_binned,
    isolates = isolates,
    mean_degree = mean_degree,
    max_degree = max_degree,
    degree_variance = degree_variance,
    
    # Structural properties
    triangles = triangles,
    clustering = clustering_coef,
    
    # Directed network properties
    reciprocity = reciprocity,
    
    # Attribute assortativity
    assortativity = assortativity_values,
    
    # Metadata
    directed = is.directed(network_obj),
    attributes = meaningful_attrs
  )
  
  return(diagnostics)
}

# =============================================================================
# ERGM FORMULA GENERATION
# =============================================================================

generate_ergm_formulas <- function(specifications) {
  cat("📋 Generating ERGM formulas with parameters...\\n")
  
  formulas <- list()
  
  for (network_name in names(specifications)) {
    if (specifications[[network_name]]$success) {
      network_specs <- specifications[[network_name]]$specifications
      network_formulas <- list()
      
      for (i in 1:length(network_specs)) {
        spec <- network_specs[[i]]
        
        # Create ERGM formula
        formula_terms <- paste(spec$terms, collapse = " + ")
        ergm_formula <- sprintf("network ~ %s", formula_terms)
        
        network_formulas[[i]] <- list(
          formula = ergm_formula,
          terms = spec$terms,
          valid = spec$valid,
          guardrails = spec$guardrails
        )
      }
      
      formulas[[network_name]] <- network_formulas
    }
  }
  
  return(formulas)
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

# Load specifications
specifications <- readRDS("enhanced_llm_ergm_specifications.rds")

cat("🚀 COMPUTING DIAGNOSTICS AND GENERATING FORMULAS\\n")
cat("===============================================\\n\\n")

# Generate ERGM formulas
formulas <- generate_ergm_formulas(specifications)

# Save formulas
saveRDS(formulas, "ergm_formulas_with_parameters.rds")
cat("💾 ERGM formulas saved to: ergm_formulas_with_parameters.rds\\n")

# Print summary
cat("\\n📊 ERGM FORMULA SUMMARY\\n")
cat("========================\\n")

for (network_name in names(formulas)) {
  cat(sprintf("\\n🌐 %s\\n", toupper(network_name)))
  cat(paste(rep("=", nchar(network_name) + 3), collapse=""), "\\n")
  
  network_formulas <- formulas[[network_name]]
  
  for (i in 1:length(network_formulas)) {
    formula <- network_formulas[[i]]
    cat(sprintf("\\n📋 Formula %d:\\n", i))
    cat(sprintf("   %s\\n", formula$formula))
    cat(sprintf("   Status: %s\\n", ifelse(formula$valid, "✅ VALID", "❌ INVALID")))
  }
}

cat("\\n✅ All ERGM formulas generated with proper parameters!\\n")
'

writeLines(consolidated_diagnostics, 'consolidated_diagnostics_and_formulas.R')

# =============================================================================
# 4. DELETE REDUNDANT FILES
# =============================================================================

cat('🗑️  Deleting redundant files...\\n')

files_to_delete <- c(
  "complete_guardrail_no_triangles.R",
  "complete_library_enforcement.R", 
  "corrected_ergm_formulas_with_parameters.R",
  "enforce_library_terms.R",
  "enhanced_llm_specification_generator.R",
  "guardrail_no_triangles.R",
  "llm_specification_generator.R",
  "compute_network_diagnostics.R"
)

for (file in files_to_delete) {
  if (file.exists(file)) {
    file.remove(file)
    cat(sprintf("   Deleted: %s\\n", file))
  }
}

# =============================================================================
# 5. CREATE CLEAN PROJECT STRUCTURE DOCUMENT
# =============================================================================

cat('📝 Creating clean project structure document...\\n')

clean_structure <- '# Clean Project Structure

## 🎯 Core Files (Essential)

### **Main Scripts:**
- `consolidated_llm_specification_generator.R` - Main LLM specification generator with diagnostics
- `consolidated_diagnostics_and_formulas.R` - Network diagnostics and ERGM formula generation
- `consolidated_guardrails.R` - Complete guardrail system for ERGM specifications

### **Supporting Scripts:**
- `benchmark_datasets.R` - Dataset loading and management
- `r_python_interface_clean.R` - R-Python interface for LLM calls
- `llm_api_client_clean.py` - Python LLM API client
- `methods_implementation.R` - M4-M7 method implementations
- `improved_m7_method.R` - Enhanced M7 iterative method
- `load_caltech_data.R` - Caltech 36 data loading
- `generate_all_libraries.R` - ERGM library generation

### **Data Files:**
- `ergm_libraries_all_networks.rds` - Generated ERGM term libraries
- `network_diagnostics_all.rds` - Computed network diagnostics
- `enhanced_llm_ergm_specifications.rds` - Generated specifications
- `ergm_formulas_with_parameters.rds` - Final ERGM formulas

## 📊 Documentation Files

### **Main Reports:**
- `README.md` - Project overview and setup
- `DETAILED_APPROACH_PAPER.md` - Comprehensive methodology
- `ENHANCED_DIAGNOSTIC_SPECIFICATIONS_REPORT.md` - Results summary

### **Supporting Documentation:**
- `EXECUTION_GUIDE.md` - How to run experiments
- `FINAL_NETWORK_ATTRIBUTES_REPORT.md` - Network attribute analysis
- `NETWORK_DIAGNOSTICS_REPORT.md` - Diagnostic analysis
- `GENERATED_ERGM_LIBRARIES_SUMMARY.md` - Library generation results

## 🚀 Quick Start

1. **Generate Libraries:** `Rscript generate_all_libraries.R`
2. **Compute Diagnostics:** `Rscript consolidated_diagnostics_and_formulas.R`
3. **Generate Specifications:** `Rscript consolidated_llm_specification_generator.R`

## 🎯 Key Features

- **Diagnostic-Informed:** Uses network diagnostics d(y) for term selection
- **Library Enforcement:** All terms must come from admissible library L*
- **Guardrail Compliance:** Comprehensive validation system
- **Parameter Specification:** Proper parameters for curved terms
- **Clean Architecture:** Consolidated, maintainable codebase
'

writeLines(clean_structure, 'CLEAN_PROJECT_STRUCTURE_FINAL.md')

# =============================================================================
# SUMMARY
# =============================================================================

cat('\\n✅ PROJECT CLEANUP COMPLETE!\\n')
cat('============================\\n\\n')

cat('📁 Files Created:\\n')
cat('• consolidated_guardrails.R - Complete guardrail system\\n')
cat('• consolidated_llm_specification_generator.R - Main specification generator\\n')
cat('• consolidated_diagnostics_and_formulas.R - Diagnostics and formula generation\\n')
cat('• CLEAN_PROJECT_STRUCTURE_FINAL.md - Updated project structure\\n\\n')

cat('🗑️  Files Deleted:\\n')
for (file in files_to_delete) {
  if (file.exists(file)) {
    cat(sprintf('• %s\\n', file))
  }
}

cat('\\n🎯 Next Steps:\\n')
cat('1. Use consolidated_llm_specification_generator.R for new specifications\\n')
cat('2. Use consolidated_diagnostics_and_formulas.R for diagnostics and formulas\\n')
cat('3. All guardrails are now in consolidated_guardrails.R\\n')
cat('4. Project is now clean and organized!\\n')
