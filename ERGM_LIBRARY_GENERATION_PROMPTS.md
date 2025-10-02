# ERGM Library Generation Prompts for All Networks

## 🎯 **Network Descriptions and Attributes for LLM Library Generation**

### **🏆 Ultra High Attribute Networks (7+ attributes)**

#### **1. Caltech 36 Facebook**
**Description**: An early snapshot of the Facebook friendship network at Caltech, where students are connected if they were Facebook friends.

**Network Details**:
- **Type**: Undirected
- **Nodes**: 769 students
- **Edges**: 16,656 friendship connections
- **Context**: University social network

**Attributes** (7 total):
- **status** (numeric, 4 unique values: 1,2,5,6)
- **gender** (numeric, 3 unique values: 1,2,0)
- **major** (numeric, 31 unique values)
- **second_major** (numeric, 36 unique values)
- **dorm** (numeric, 9 unique values)
- **year** (numeric, 18 unique values: 0-2010)
- **high_school** (numeric, 501 unique values)

**LLM Prompt**:
```
Network: undirected university friendship network, 769 students at Caltech
Attributes: status (4 categories), gender (3 categories), major (31 categories), second_major (36 categories), dorm (9 categories), year (18 categories), high_school (501 categories)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)

Return only the terms, comma-separated, no explanations.
```

---

#### **2. Lazega Lawyers**
**Description**: A corporate law firm network showing who turns to whom for advice, collaboration, and social interaction among lawyers.

**Network Details**:
- **Type**: Directed
- **Nodes**: 71 lawyers
- **Edges**: 1,574 professional relationships
- **Context**: Organizational professional network

**Attributes** (8 total):
- **age** (numeric, 33 unique values)
- **gender** (character: man, woman)
- **office** (character: Boston, Hartford, Providence)
- **practice** (character: litigation, corporate)
- **school** (character: Harvard/Yale, other, UConnecticut)
- **seniority** (numeric, 71 unique values)
- **status** (character: partner, associate)
- **yrs_frm** (numeric, 27 unique values)

**LLM Prompt**:
```
Network: directed organizational professional network, 71 lawyers in corporate law firm
Attributes: age (33 unique values), gender (man/woman), office (Boston/Hartford/Providence), practice (litigation/corporate), school (Harvard/Yale/other/UConnecticut), seniority (71 unique values), status (partner/associate), yrs_frm (27 unique values)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)
- Directed terms (mutual, asymmetric, transitive)

Return only the terms, comma-separated, no explanations.
```

---

### **🔶 High Attribute Networks (3-6 attributes)**

#### **3. Krackhardt High-Tech Managers**
**Description**: A small high-tech company's managers, mapping advice and friendship ties to reveal informal influence alongside the formal hierarchy.

**Network Details**:
- **Type**: Directed
- **Nodes**: 21 managers
- **Edges**: 190 professional relationships
- **Context**: Small organizational hierarchy

**Attributes** (6 total):
- **Age** (integer, 16 unique values)
- **Department** (integer, 5 unique values)
- **Level** (integer, 3 unique values)
- **Tenure** (numeric, 21 unique values)
- **x** (numeric, 21 unique values)
- **y** (numeric, 21 unique values)

**LLM Prompt**:
```
Network: directed small organizational hierarchy network, 21 managers in high-tech company
Attributes: Age (16 unique values), Department (5 unique values), Level (3 unique values), Tenure (21 unique values), x (21 unique values), y (21 unique values)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)
- Directed terms (mutual, asymmetric, transitive)

Return only the terms, comma-separated, no explanations.
```

---

#### **4. Glasgow s50 Teenage Friends**
**Description**: A classroom of Glasgow schoolchildren, with networks of reported friendships and social connections among pupils.

**Network Details**:
- **Type**: Directed
- **Nodes**: 50 students
- **Edges**: 113 friendship connections
- **Context**: School classroom social network

**Attributes** (4 total):
- **alcohol** (integer, 5 unique values)
- **drugs** (integer, 3 unique values)
- **smoking** (integer, 5 unique values)
- **sport** (integer, 3 unique values)

**LLM Prompt**:
```
Network: directed school classroom friendship network, 50 students in Glasgow
Attributes: alcohol (5 categories), drugs (3 categories), smoking (5 categories), sport (3 categories)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)
- Directed terms (mutual, asymmetric, transitive)

Return only the terms, comma-separated, no explanations.
```

---

#### **5. Enron Emails**
**Description**: The email communication network inside the Enron corporation, reconstructed from real employee messages during the company's rise and collapse.

**Network Details**:
- **Type**: Directed
- **Nodes**: 184 employees
- **Edges**: 3,129 email communications
- **Context**: Corporate communication network

**Attributes** (4 total):
- **dept** (character, 31 unique: Specialist, Enron Online, etc.)
- **email_id** (character, 184 unique identifiers)
- **person_name** (character, 126 unique names)
- **role** (character, 10 unique: Employee, Vice President, etc.)

**LLM Prompt**:
```
Network: directed corporate email communication network, 184 employees at Enron
Attributes: dept (31 departments), email_id (184 unique identifiers), person_name (126 unique names), role (10 roles: Employee, Vice President, etc.)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)
- Directed terms (mutual, asymmetric, transitive)

Return only the terms, comma-separated, no explanations.
```

---

#### **6. Faux Mesa High**
**Description**: A synthetic school friendship network built to mimic the structure of real student social networks.

**Network Details**:
- **Type**: Undirected
- **Nodes**: 205 students
- **Edges**: 203 friendship connections
- **Context**: Synthetic school social network

**Attributes** (3 total):
- **Grade** (numeric, 6 unique values)
- **Race** (character, 5 unique: Hisp, NatAm, White, Other, Black)
- **Sex** (character, 2 unique: F, M)

**LLM Prompt**:
```
Network: undirected synthetic school friendship network, 205 high school students
Attributes: Grade (6 categories), Race (Hisp/NatAm/White/Other/Black), Sex (F/M)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)

Return only the terms, comma-separated, no explanations.
```

---

#### **7. Faux Dixon High**
**Description**: Another synthetic school friendship network, representing interactions and friendships in a fictional high school.

**Network Details**:
- **Type**: Undirected
- **Nodes**: 248 students
- **Edges**: 978 friendship connections
- **Context**: Synthetic school social network

**Attributes** (3 total):
- **grade** (integer, 6 unique values)
- **race** (character, 4 unique: W, B, O, H)
- **sex** (integer, 2 unique values)

**LLM Prompt**:
```
Network: undirected synthetic school friendship network, 248 high school students
Attributes: grade (6 categories), race (W/B/O/H), sex (2 categories)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)

Return only the terms, comma-separated, no explanations.
```

---

#### **8. Faux Magnolia High**
**Description**: A third synthetic high school network, designed to resemble typical adolescent friendship structures.

**Network Details**:
- **Type**: Undirected
- **Nodes**: 1,461 students
- **Edges**: 974 friendship connections
- **Context**: Large synthetic school social network

**Attributes** (3 total):
- **Grade** (numeric, 6 unique values)
- **Race** (character, 6 unique: Black, Hisp, White, etc.)
- **Sex** (character, 2 unique: F, M)

**LLM Prompt**:
```
Network: undirected large synthetic school friendship network, 1461 high school students
Attributes: Grade (6 categories), Race (Black/Hisp/White/etc.), Sex (F/M)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)

Return only the terms, comma-separated, no explanations.
```

---

#### **9. Florentine Families**
**Description**: The network of prominent Renaissance families in Florence, linked through marriage and business ties, showing how the Medici rose to power.

**Network Details**:
- **Type**: Undirected
- **Nodes**: 16 families
- **Edges**: 20 marriage/business connections
- **Context**: Historical elite social network

**Attributes** (3 total):
- **priorates** (numeric, 10 unique values)
- **totalties** (numeric, 12 unique values)
- **wealth** (numeric, 14 unique values)

**LLM Prompt**:
```
Network: undirected historical elite social network, 16 Renaissance families in Florence
Attributes: priorates (10 unique values), totalties (12 unique values), wealth (14 unique values)

Generate a library of ERGM terms including:
- Basic terms (edges, degree, gwdegree)
- Homophily terms (nodematch, absdiff)
- Structural terms (gwesp, gwdsp, triangles)
- Attribute terms (nodefactor, nodecov)

Return only the terms, comma-separated, no explanations.
```

---

## 🎯 **Usage Instructions**

1. **Copy the appropriate prompt** for each network
2. **Use with `generate_llm_library_clean()`** function
3. **Replace network_description and node_attributes** with the specific values
4. **Generate context-specific ERGM term libraries** for each network

## 📊 **Summary**

- **Total Networks**: 9 active networks
- **Ultra High Attribute**: 2 networks (7-8 attributes)
- **High Attribute**: 7 networks (3-6 attributes)
- **All networks** have rich attributes suitable for comprehensive ERGM testing
