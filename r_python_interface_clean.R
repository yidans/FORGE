# Clean R-Python Interface for LLM Methods M4-M7
# No Unicode issues - R-compatible
library(reticulate)

# Setup Python interface
setup_python_interface_clean <- function() {
  # Configure Python path if not already set
  if (!py_available()) {
    tryCatch({
      use_python('/Users/toyhtoza/anaconda3/bin/python3', required=TRUE)
    }, error = function(e) {
      stop("Python not available. Install with: install.packages('reticulate')")
    })
  }
  
  tryCatch({
    py_run_file("/Users/toyhtoza/Desktop/ERGM/llm_api_client_clean.py")
    return(TRUE)
  }, error = function(e) {
    stop("Error loading Python modules: ", e$message)
  })
}

# =============================================================================
# LIBRARY GENERATION (ONE-TIME STEP)
# =============================================================================

# Generate library (one-time step)
generate_llm_library_clean <- function(model = "openai/gpt-4o-mini",
                                      network_description = "undirected school friendship network, ~200 high school students",
                                      node_attributes = "Grade (9-12), Race (multiple categories), Sex (M/F)") {
  if (!setup_python_interface_clean()) {
    return(list(success = FALSE, error = "Python interface not available"))
  }
  tryCatch({
    client <- py$ERGMSpecificationClient()
    result <- client$generate_library(model, network_description, node_attributes, temperature = 0.0)
    if (result$success) {
      return(list(success = TRUE, content = result$content, method = "Library_Generation", model = model))
    } else {
      return(list(success = FALSE, error = result$error))
    }
  }, error = function(e) {
    return(list(success = FALSE, error = as.character(e)))
  })
}

# =============================================================================
# M7 ITERATIVE INTERFACE
# =============================================================================

# M7: LLM-Iterative (progressive refinement with GOF feedback)
call_llm_iterative_m7_clean <- function(model = "openai/gpt-4o-mini", 
                                       library_content = NULL, 
                                       current_terms = NULL, 
                                       aic = NULL, 
                                       bic = NULL, 
                                       converged = NULL, 
                                       gof_feedback = NULL,
                                       avoid_terms = NULL,
                                       tried_terms = NULL) {
  if (!setup_python_interface_clean()) {
    return(list(success = FALSE, error = "Python interface not available"))
  }
  if (is.null(library_content)) {
    return(list(success = FALSE, error = "Library content required"))
  }
  if (is.null(current_terms)) {
    current_terms <- c("edges")
  }
  if (is.null(avoid_terms)) {
    avoid_terms <- list()
  }
  if (is.null(tried_terms)) {
    tried_terms <- list()
  }
  tryCatch({
    client <- py$ERGMSpecificationClient()
    result <- client$method_m7_llm_iterative(
      model, library_content, current_terms, aic, bic, converged, gof_feedback, 
      avoid_terms, tried_terms, temperature = 0.0
    )
    if (result$success) {
      return(list(success = TRUE, content = result$content, method = "M7_Iterative", model = model))
    } else {
      return(list(success = FALSE, error = result$error))
    }
  }, error = function(e) {
    return(list(success = FALSE, error = as.character(e)))
  })
}

# =============================================================================
# DIRECT LLM CALL FUNCTION
# =============================================================================

# Direct LLM call with custom prompts
call_llm_direct_clean <- function(model = "openai/gpt-4o-mini", 
                                 system_prompt = NULL, 
                                 user_prompt = NULL, 
                                 temperature = 0.0) {
  if (!setup_python_interface_clean()) {
    return(list(success = FALSE, error = "Python interface not available"))
  }
  if (is.null(system_prompt) || is.null(user_prompt)) {
    return(list(success = FALSE, error = "System and user prompts required"))
  }
  tryCatch({
    client <- py$ERGMSpecificationClient()
    result <- client$client$call_llm(
      model, system_prompt, user_prompt, temperature
    )
    if (result$success) {
      return(list(success = TRUE, content = result$content, model = model))
    } else {
      return(list(success = FALSE, error = result$error))
    }
  }, error = function(e) {
    return(list(success = FALSE, error = as.character(e)))
  })
}

# =============================================================================
# TESTING FUNCTION
# =============================================================================

test_clean_interface <- function() {
  cat("Testing Clean R-Python Interface\n")
  cat("================================\n")
  
  # Test library generation
  cat("Step 1: Generating ERGM terms library...\n")
  library_result <- generate_llm_library_clean()
  
  if (!library_result$success) {
    cat("Library generation failed:", library_result$error, "\n")
    return(FALSE)
  }
  
  cat("Library generated successfully\n")
  cat("Content length:", nchar(library_result$content), "characters\n\n")
  
  # Test M7 iterative
  cat("Step 2: Testing M7 Iterative...\n")
  m7_result <- call_llm_iterative_m7_clean(
    library_content = library_result$content,
    current_terms = c("edges", "nodematch('Race')"),
    aic = 1000.0,
    bic = 1010.0,
    converged = TRUE,
    gof_feedback = "Basic model - needs structural terms"
  )
  
  if (m7_result$success) {
    cat("M7 Iterative call successful\n")
    cat("Response:", substr(m7_result$content, 1, 200), "...\n")
    return(TRUE)
  } else {
    cat("M7 Iterative failed:", m7_result$error, "\n")
    return(FALSE)
  }
}

cat("Clean R-Python LLM interface loaded successfully.\n")
cat("Available functions:\n")
cat("- generate_llm_library_clean() - Generate ERGM terms library\n")
cat("- call_llm_iterative_m7_clean() - M7: Iterative method\n")
cat("- test_clean_interface() - Test the interface\n")
cat("\nMake sure to set OPENROUTER_API_KEY environment variable before using.\n")
