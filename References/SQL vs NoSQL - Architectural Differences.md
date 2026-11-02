---
title: SQL vs NoSQL — Architectural Differences
created: 2026-11-02
tags:
  - databases
  - architecture
  - sql
  - nosql
  - research
type: reference
status: reference
---

# SQL vs NoSQL — Architectural Differences

> [!summary] TL;DR
> **SQL (relational)** databases store data in normalized tables with a fixed schema, use a declarative query language (SQL) with joins, and are built around strong **ACID** transactions, traditionally on a single primary node that scales **vertically**.
> **NoSQL** is an umbrella term for non-relational systems (document, key-value, wide-column, graph) that trade some of those guarantees for **flexible schemas**, **access-pattern-driven data modeling**, and **horizontal scale-out** via built-in sharding and replication, often with tunable or eventual consistency (**BASE**).
> The line has blurred a lot: Postgres has JSONB, MongoDB has multi-document ACID transactions, and **NewSQL** systems (Spanner, CockroachDB, TiDB, YugabyteDB) offer SQL + ACID + horizontal scale.

---

## Table of Contents
1. [[#1. Quick Comparison]]
2. [[#2. Data Model]]
3. [[#3. Schema Design Philosophy]]
4. [[#4. Query Languages & Access Patterns]]
5. [[#5. Storage Engine Internals]]
6. [[#6. Transactions: ACID vs BASE]]
7. [[#7. Distributed Systems Theory: CAP & PACELC]]
8. [[#8. Scaling Architecture]]
9. [[#9. Replication Models]]
10. [[#10. Consistency Models]]
11. [[#11. Indexing]]
12. [[#12. NoSQL Families in Depth]]
13. [[#13. NewSQL & Multi-Model Convergence]]
14. [[#14. Operational Considerations]]
15. [[#15. Use-Case Fit]]
16. [[#16. Decision Guide]]
17. [[#17. Common Misconceptions]]
18. [[#18. Glossary]]

---

## 1. Quick Comparison

| Dimension | SQL / Relational | NoSQL |
|---|---|---|
| **Data model** | Tables of rows & columns; relations via foreign keys | Documents, key-value pairs, wide-column families, or graphs |
| **Schema** | Schema-on-write; enforced by the DB (DDL) | Schema-on-read / flexible; enforced by the application (optional validation) |
| **Query language** | Standardized SQL (ISO/IEC 9075) | Product-specific APIs/languages (MQL, CQL, Cypher, Redis commands, DynamoDB API) |
| **Joins** | First-class, optimized by a cost-based planner | Usually limited or absent; data is denormalized or embedded |
| **Transactions** | Multi-row, multi-table ACID by default | Varies: often single-record atomicity; some offer multi-document ACID |
| **Consistency** | Strong (within a node / primary) | Often tunable; eventual consistency common in distributed modes |
| **Scaling** | Traditionally vertical (bigger machine) + read replicas | Horizontal by design (sharding/partitioning built in) |
| **Storage engine** | Typically B+tree, row-oriented pages | Often LSM-tree (Cassandra, RocksDB-based), B-tree (MongoDB WiredTiger), in-memory (Redis) |
| **Data modeling driver** | The *entities* and their relationships (normalize) | The *queries* the app will run (model per access pattern) |
| **Integrity** | Constraints: PK, FK, UNIQUE, CHECK, NOT NULL | Mostly application-enforced |
| **Maturity / tooling** | ~50 years; huge ecosystem of BI/ORM/reporting tools | ~15–20 years; tooling varies by product |
| **Typical examples** | PostgreSQL, MySQL, SQL Server, Oracle, SQLite | MongoDB, Cassandra, Redis, DynamoDB, Neo4j, Couchbase, HBase |

---

## 2. Data Model

### Relational model
Based on E.F. Codd's relational model (1970). Data is organized into **relations** (tables) of **tuples** (rows) with typed **attributes** (columns). Relationships are expressed through **keys**, and data is reassembled at query time with joins.

```
customers                         orders
+----+---------+                  +-----+-------------+--------+
| id | name    |                  | id  | customer_id | total  |
+----+---------+                  +-----+-------------+--------+
| 1  | Ada     | <──────────────  | 101 | 1           | 42.00  |
| 2  | Linus   |                  | 102 | 1           | 17.50  |
+----+---------+                  +-----+-------------+--------+
```

### NoSQL models
The same data in a **document** store, embedded to match how it is read:

```json
{
  "_id": 1,
  "name": "Ada",
  "orders": [
    { "id": 101, "total": 42.00 },
    { "id": 102, "total": 17.50 }
  ]
}
```

| Model | Unit of storage | Relationships expressed by | Shape |
|---|---|---|---|
| Relational | Row in a table | Foreign keys + joins | Flat, uniform rows |
| Document | JSON/BSON document | Embedding or manual references | Nested, hierarchical, per-document variation |
| Key-value | Opaque value under a key | None (app-level) | Blob / simple data structures |
| Wide-column | Row (partition key + clustering columns) in a column family | Denormalized tables per query | Sparse, sorted rows within partitions |
| Graph | Nodes & edges, both with properties | Edges are first-class stored objects | Network |

> [!note] Impedance mismatch
> Object-oriented application code works with nested objects; relational tables are flat. ORMs (Hibernate, SQLAlchemy, Prisma) bridge this. Document databases reduce the mismatch because a document maps closely to an object.

---

## 3. Schema Design Philosophy

| Aspect | SQL | NoSQL |
|---|---|---|
| When schema is applied | **On write** — invalid data is rejected | **On read** — the app interprets whatever is stored |
| Schema changes | `ALTER TABLE` migrations; may lock or rewrite tables (many modern engines do online DDL) | Add fields any time; old and new shapes coexist; migrate lazily or via background jobs |
| Normalization | Normalize (3NF/BCNF) to remove redundancy and update anomalies | **Denormalize** deliberately; duplicate data to avoid joins |
| Design starting point | "What are the entities and relationships?" | "What are the queries, and how often?" |
| Integrity enforcement | Database (constraints, triggers) | Application code (plus optional JSON Schema validation in MongoDB, etc.) |
| Cost of a new query pattern | Usually low — write a new query, maybe add an index | Can be high — may need a new table/collection/index shaped for that query |

### Normalization vs denormalization trade-off

| | Normalized (SQL style) | Denormalized (NoSQL style) |
|---|---|---|
| Storage | Minimal redundancy | Data duplicated |
| Writes | Update one place | Update every copy (risk of drift) |
| Reads | Joins needed | Single lookup, fast and predictable |
| Flexibility | Ad-hoc queries are easy | Optimized for known access patterns |
| Consistency risk | Low | Higher (copies can diverge) |

> [!tip] DynamoDB / Cassandra modeling rule
> In wide-column and key-value stores you often design **one table per query** (Cassandra) or a **single-table design** with overloaded keys (DynamoDB). You list the access patterns *first*, then design keys.

---

## 4. Query Languages & Access Patterns

| Feature | SQL | MongoDB (MQL) | Cassandra (CQL) | Neo4j (Cypher) | Redis | DynamoDB |
|---|---|---|---|---|---|---|
| Style | Declarative | JSON-based query + aggregation pipeline | SQL-like, restricted | Declarative pattern matching | Imperative commands | API calls (GetItem, Query, Scan) + PartiQL |
| Joins | Full (inner, outer, cross, self) | `$lookup` (left outer join) in aggregation | None | Path traversal (native) | None | None |
| Aggregation | `GROUP BY`, window functions | Aggregation pipeline | Limited (on a partition) | Built-in aggregate functions | Limited per data structure | None server-side (use streams/analytics) |
| Ad-hoc queries | Excellent | Good | Poor — must query by partition key | Good for graph queries | Key-based only | Poor — key/index based |
| Query optimizer | Cost-based planner | Query planner with plan cache | Minimal (query must match the model) | Cost-based planner | N/A | N/A |

**Example: "orders for customer 1"**

```sql
-- SQL
SELECT o.id, o.total
FROM orders o JOIN customers c ON c.id = o.customer_id
WHERE c.id = 1;
```

```js
// MongoDB (embedded model)
db.customers.findOne({ _id: 1 }, { orders: 1 })
```

```sql
-- Cassandra: table designed for this exact query
SELECT order_id, total FROM orders_by_customer WHERE customer_id = 1;
```

```cypher
// Neo4j
MATCH (c:Customer {id: 1})-[:PLACED]->(o:Order) RETURN o.id, o.total;
```

---

## 5. Storage Engine Internals

This is one of the biggest *architectural* differences, and it sits below the data model.

### B+tree (classic relational: PostgreSQL, MySQL InnoDB, SQL Server, Oracle)
- Data lives in fixed-size **pages** (e.g. 8 KB in Postgres, 16 KB in InnoDB) arranged as a balanced tree.
- Updates are made **in place** (or as a new tuple version in Postgres MVCC), protected by a **Write-Ahead Log (WAL)** for durability.
- Excellent for **read-heavy** and mixed workloads and for range scans; random writes cause page splits and random I/O.

### LSM-tree (Log-Structured Merge: Cassandra, ScyllaDB, HBase, RocksDB, LevelDB; used inside CockroachDB, TiKV, YugabyteDB)
- Writes go to a commit log and an in-memory **memtable**, which is flushed as immutable sorted files (**SSTables**).
- Background **compaction** merges SSTables and discards overwritten or deleted (tombstoned) data.
- **Bloom filters** let reads skip SSTables that cannot contain a key.
- Excellent **write throughput** (sequential I/O); reads may touch several files.

```mermaid
flowchart LR
  subgraph BTree["B+tree engine"]
    W1[Write] --> WAL1[WAL] --> P[Update page in place]
    R1[Read] --> T[Traverse tree: root → leaf]
  end
  subgraph LSM["LSM-tree engine"]
    W2[Write] --> CL[Commit log] --> MT[Memtable]
    MT -->|flush| S1[SSTable L0]
    S1 -->|compaction| S2[SSTable L1..Ln]
    R2[Read] --> MT
    R2 --> BF[Bloom filters] --> S2
  end
```

| Property | B+tree | LSM-tree |
|---|---|---|
| Write pattern | Random, in-place | Sequential, append-only |
| Write amplification | Moderate | Can be high (from compaction) |
| Read amplification | Low (one tree path) | Higher (memtable + several SSTables) |
| Space amplification | Fragmentation in pages | Obsolete versions until compaction |
| Best for | Read-heavy, OLTP with updates | Write-heavy ingestion, time-series, logs |
| Deletes | Remove in place | Tombstones (can hurt reads until compacted) |

### Other engine types
| Engine | Used by | Notes |
|---|---|---|
| WiredTiger (B-tree, with document-level concurrency and compression) | MongoDB | Default since MongoDB 3.2 |
| In-memory + snapshot/AOF persistence | Redis | Data must fit in RAM; RDB snapshots and/or append-only file |
| Native graph storage (index-free adjacency) | Neo4j | Each node points directly to its relationships; traversal cost depends on the size of the neighbourhood, not the whole graph |
| Columnar | Snowflake, BigQuery, ClickHouse, Redshift | Analytical (OLAP) SQL engines — "SQL" does not imply row storage |

> [!warning] Don't confuse "wide-column" with "columnar"
> Cassandra/HBase are **wide-column** (row-partitioned, with flexible columns per row). ClickHouse/Redshift are **columnar** (each column stored separately for analytics). They are architecturally very different.

---

## 6. Transactions: ACID vs BASE

### ACID (relational default)
| Property | Meaning | How it is implemented |
|---|---|---|
| **Atomicity** | All operations in a transaction happen, or none do | WAL / undo logs, rollback |
| **Consistency** | Transactions move the DB between valid states (constraints hold) | Constraints, triggers, FK checks |
| **Isolation** | Concurrent transactions don't interfere (to a chosen level) | Locks (2PL) and/or MVCC |
| **Durability** | Committed data survives crashes | WAL fsync, replication |

### BASE (common NoSQL stance)
| Property | Meaning |
|---|---|
| **Basically Available** | The system responds even during partial failures |
| **Soft state** | State may change over time without new input (as replicas converge) |
| **Eventual consistency** | Given no new writes, all replicas eventually agree |

### SQL isolation levels (ANSI) and anomalies

| Isolation level | Dirty read | Non-repeatable read | Phantom read | Notes |
|---|---|---|---|---|
| Read Uncommitted | Possible | Possible | Possible | Postgres treats it as Read Committed |
| Read Committed | Prevented | Possible | Possible | **Postgres, Oracle, SQL Server default** |
| Repeatable Read | Prevented | Prevented | Possible (per ANSI) | **MySQL InnoDB default**; Postgres implements it as snapshot isolation (no phantoms) |
| Serializable | Prevented | Prevented | Prevented | Postgres uses SSI; **CockroachDB default** |

### Transaction support across NoSQL systems

| System | Atomicity scope | Multi-record ACID? |
|---|---|---|
| MongoDB | Single document always atomic | Yes — multi-document transactions since 4.0 (replica sets) and 4.2 (sharded clusters); slower, recommended sparingly |
| Cassandra | Single partition (batches) | No general ACID; **lightweight transactions** (Paxos-based compare-and-set) per partition |
| DynamoDB | Single item | Yes — `TransactWriteItems` / `TransactGetItems` (limited number of items per transaction) |
| Redis | Single command | `MULTI/EXEC` runs commands in order without interleaving, but has **no rollback**; Lua scripts run atomically |
| Neo4j | Full | Yes — ACID transactions |
| HBase | Single row | No multi-row ACID |
| Couchbase | Single document | Yes — multi-document ACID transactions (since 6.5) |

---

## 7. Distributed Systems Theory: CAP & PACELC

### CAP theorem (Brewer, 2000; proven by Gilbert & Lynch, 2002)
When a **network Partition** happens, a distributed system must choose between **Consistency** (linearizability) and **Availability** (every request gets a non-error response).

> [!important] CAP is often misquoted
> It is **not** "pick 2 of 3". Partitions are not optional in a distributed system, so the real choice is **C vs A *during a partition***. A single-node relational DB is not "CA" in any useful sense — it is simply not distributed.

### PACELC (Abadi, 2010)
**If Partition → choose A or C; Else (normal operation) → choose Latency or Consistency.** This captures the everyday trade-off that CAP ignores.

| System | During partition (P) | Else (E) | Classification | Notes |
|---|---|---|---|---|
| Cassandra / ScyllaDB | Availability | Latency | PA/EL | Tunable — `QUORUM` reads+writes give stronger consistency |
| DynamoDB | Availability | Latency | PA/EL | Strongly consistent reads available on request |
| Riak | Availability | Latency | PA/EL | Dynamo-style |
| MongoDB | Consistency (single primary per shard) | Consistency | Commonly PC/EC | Depends on read/write concern settings |
| HBase | Consistency | Consistency | PC/EC | Single region server owns each row range |
| Google Spanner | Consistency | Consistency | PC/EC | TrueTime gives external consistency |
| CockroachDB | Consistency | Consistency | PC/EC | Raft per range |
| PostgreSQL w/ async replicas | — | Latency (replica reads may be stale) | — | Sync replication trades latency for consistency |

---

## 8. Scaling Architecture

```mermaid
flowchart TB
  subgraph V["Vertical scaling (classic SQL)"]
    A[App] --> P[(Primary<br/>bigger CPU/RAM/SSD)]
    P -.async/sync replication.-> R1[(Read replica)]
    P -.-> R2[(Read replica)]
  end
  subgraph H["Horizontal scaling (NoSQL / NewSQL)"]
    B[App] --> RT[Router / coordinator / client driver]
    RT --> S1[(Shard 1)]
    RT --> S2[(Shard 2)]
    RT --> S3[(Shard 3)]
  end
```

| Aspect | Traditional SQL | NoSQL (distributed) |
|---|---|---|
| Primary strategy | Scale **up** (bigger machine) | Scale **out** (add nodes) |
| Read scaling | Read replicas | Replicas + spreading partitions across nodes |
| Write scaling | Bounded by a single primary unless sharded | Writes spread across partitions/shards |
| Sharding | Manual / external (application sharding, Vitess for MySQL, Citus for Postgres) | Built in (MongoDB sharding, Cassandra token ring, DynamoDB partitions) |
| Rebalancing | Manual, operationally heavy | Automatic or semi-automatic |
| Cross-shard queries | Joins across shards are expensive | Avoided by design (query by partition key) |

### Partitioning strategies

| Strategy | How keys map to nodes | Pros | Cons | Used by |
|---|---|---|---|---|
| **Hash partitioning** | `hash(key) mod N` or consistent hashing | Even distribution | Range scans span all nodes | Cassandra, DynamoDB, Redis Cluster (hash slots) |
| **Range partitioning** | Contiguous key ranges per node | Efficient range scans | Hotspots with sequential keys | HBase, Bigtable, CockroachDB, MongoDB (ranged shard keys) |
| **Directory / lookup** | A lookup table maps keys to shards | Flexible placement | The lookup service is a dependency | Vitess, custom setups |
| **Consistent hashing + vnodes** | Ring of tokens; each node owns many small ranges | Little data moves when nodes join or leave | More complex | Cassandra, Riak, Dynamo |

> [!warning] Hot partitions
> In hash/range-partitioned stores, a poorly chosen partition key (e.g. `date` or a celebrity user's ID) concentrates traffic on one node. Choosing the partition key is *the* most important modeling decision in Cassandra and DynamoDB.

---

## 9. Replication Models

| Model | Description | Write path | Conflict handling | Examples |
|---|---|---|---|---|
| **Single-leader (primary/replica)** | One node accepts writes; others copy its log | Leader only | None needed (single writer) | PostgreSQL, MySQL, MongoDB replica sets, Redis |
| **Multi-leader** | Several nodes accept writes, often one per region | Any leader | Required (last-write-wins, CRDTs, custom) | MySQL Group Replication (multi-primary), CouchDB, Couchbase XDCR |
| **Leaderless (Dynamo-style)** | Client/coordinator writes to N replicas; quorum W, reads quorum R | Any replica | Timestamps (LWW), read repair, hinted handoff, anti-entropy (Merkle trees) | Cassandra, ScyllaDB, Riak |
| **Consensus-based (Raft/Paxos)** | Each data range has a group that agrees on every write | Leader of the group, committed after majority acknowledgment | Prevented by consensus | CockroachDB, TiKV, YugabyteDB, Spanner, etcd, MongoDB (Raft-like elections) |

### Quorum math (leaderless)
With **N** replicas, write quorum **W** and read quorum **R**:
- **R + W > N** → every read quorum overlaps the latest write quorum → strong(er) consistency.
- Example: N=3, W=2, R=2 (Cassandra `QUORUM`/`QUORUM`).
- N=3, W=1, R=1 → lowest latency, eventual consistency.

| Cassandra consistency level | Replicas that must respond |
|---|---|
| `ONE` | 1 |
| `QUORUM` | ⌊N/2⌋ + 1 (across all DCs) |
| `LOCAL_QUORUM` | Quorum within the local data center |
| `EACH_QUORUM` | Quorum in every data center (writes) |
| `ALL` | All N |

### Sync vs async replication
| | Synchronous | Asynchronous |
|---|---|---|
| Durability on primary failure | No data loss | Possible loss of recent writes |
| Write latency | Higher (waits for replica) | Lower |
| Availability | Write stalls if replica is down | Unaffected |
| Typical use | Financial systems, Postgres `synchronous_commit` | Read replicas, cross-region copies |

---

## 10. Consistency Models

From strongest to weakest:

| Model | Guarantee | Typical systems |
|---|---|---|
| **Strict serializability / external consistency** | Transactions appear in a single order matching real time | Spanner, FaunaDB |
| **Linearizability** | Each single-object operation appears instantaneous and ordered in real time | etcd, ZooKeeper, single-primary reads |
| **Serializability** | Transactions equal *some* serial order (not necessarily real time) | Postgres SERIALIZABLE, CockroachDB |
| **Snapshot isolation** | Each transaction sees a consistent snapshot; write skew possible | Postgres REPEATABLE READ, Oracle "serializable" |
| **Causal consistency** | Cause-and-effect ordering is preserved | MongoDB causal sessions |
| **Read-your-writes / session** | A client always sees its own writes | Cosmos DB "Session", MongoDB sessions |
| **Monotonic reads** | A client never sees time go backward | Many session guarantees |
| **Eventual consistency** | Replicas converge if writes stop | Cassandra (`ONE`), DynamoDB default reads, DNS |

> [!example] Azure Cosmos DB consistency levels
> Strong → Bounded Staleness → Session (default) → Consistent Prefix → Eventual. A clear example of NoSQL exposing consistency as a dial rather than a fixed property.

---

## 11. Indexing

| Index type | SQL support | NoSQL support |
|---|---|---|
| Primary key | Clustered (InnoDB, SQL Server) or heap + index (Postgres) | Always present (`_id`, partition key, row key) |
| Secondary B-tree | Standard | MongoDB (rich), DynamoDB GSI/LSI, Cassandra (limited, use carefully) |
| Composite / compound | Standard | MongoDB compound indexes; Cassandra clustering columns |
| Full-text | Postgres `tsvector`/GIN, MySQL FULLTEXT | MongoDB text / Atlas Search, Elasticsearch, Redis Search |
| Geospatial | PostGIS, SQL Server spatial | MongoDB 2dsphere, Redis GEO |
| JSON path | Postgres GIN on JSONB, MySQL generated columns | Native in document stores |
| Inverted / bitmap | Oracle bitmap, Postgres GIN | Elasticsearch (core design) |
| Vector (ANN) | pgvector (HNSW/IVFFlat) | MongoDB Atlas Vector Search, Redis, dedicated vector DBs |

**Key architectural difference:** in a distributed NoSQL store a secondary index is either **local** (each partition indexes its own data, so queries scatter-gather to all partitions) or **global** (partitioned by the indexed value, so writes touch several partitions and the index is often updated asynchronously — DynamoDB GSIs are eventually consistent).

---

## 12. NoSQL Families in Depth

### 12.1 Key-Value stores
| Attribute | Detail |
|---|---|
| Model | `key → value` (value is opaque or a typed structure) |
| Examples | Redis, Memcached, DynamoDB (also document-like), Riak KV, etcd |
| Strengths | Sub-millisecond lookups, simple, very scalable |
| Weaknesses | No querying by value (except Redis structures/modules); no relationships |
| Use cases | Caching, sessions, rate limiting, leaderboards (Redis sorted sets), feature flags, config |

### 12.2 Document stores
| Attribute | Detail |
|---|---|
| Model | Self-describing JSON/BSON documents grouped into collections |
| Examples | MongoDB, Couchbase, CouchDB, Firestore, Amazon DocumentDB |
| Strengths | Flexible schema, natural mapping to objects, rich queries & secondary indexes |
| Weaknesses | Joins are limited; very large or unbounded arrays are an anti-pattern (MongoDB 16 MB document limit) |
| Use cases | Content management, catalogs, user profiles, mobile backends |

### 12.3 Wide-column stores
| Attribute | Detail |
|---|---|
| Model | Tables with rows identified by a **partition key**, sorted by **clustering columns**; sparse columns |
| Examples | Apache Cassandra, ScyllaDB, HBase, Google Bigtable |
| Strengths | Huge write throughput, linear scale-out, multi-DC replication |
| Weaknesses | Query flexibility is very limited; one table per query pattern; tombstone pitfalls |
| Use cases | Time-series, IoT telemetry, messaging inboxes, event logs, activity feeds |

### 12.4 Graph databases
| Attribute | Detail |
|---|---|
| Model | Nodes, relationships (edges), and properties on both (property graph) or RDF triples |
| Examples | Neo4j, Amazon Neptune, ArangoDB (multi-model), JanusGraph, TigerGraph |
| Strengths | Multi-hop traversals stay fast where recursive SQL joins slow down |
| Weaknesses | Harder to shard (graph partitioning is hard); niche tooling |
| Use cases | Fraud detection, recommendations, social networks, knowledge graphs, network/IT topology |

### 12.5 Other specialized types
| Type | Examples | Notes |
|---|---|---|
| Search engines | Elasticsearch, OpenSearch, Solr | Inverted-index document stores for full-text and log analytics |
| Time-series | InfluxDB, TimescaleDB (Postgres extension), Prometheus | Optimized for time-stamped append workloads |
| Vector | Pinecone, Milvus, Weaviate, Qdrant | Approximate nearest-neighbour search for embeddings |

### Family comparison

| | Key-Value | Document | Wide-Column | Graph |
|---|---|---|---|---|
| Query flexibility | ★☆☆☆ | ★★★★ | ★★☆☆ | ★★★☆ (graph queries) |
| Write scalability | ★★★★ | ★★★☆ | ★★★★ | ★★☆☆ |
| Relationship handling | ★☆☆☆ | ★★☆☆ | ★☆☆☆ | ★★★★ |
| Schema flexibility | ★★★★ | ★★★★ | ★★★☆ | ★★★☆ |
| Modeling complexity | Low | Medium | High | Medium |

---

## 13. NewSQL & Multi-Model Convergence

The strict SQL-vs-NoSQL split is largely historical. Both sides have borrowed from each other.

### NewSQL / Distributed SQL
| System | Architecture | Consistency | Notable feature |
|---|---|---|---|
| Google Spanner | Paxos groups + TrueTime atomic clocks | External consistency | Globally distributed ACID |
| CockroachDB | Raft per range on a Pebble (LSM) store | Serializable (default) | Postgres wire-compatible |
| YugabyteDB | Raft + DocDB (RocksDB-based) | Serializable / snapshot | Postgres-compatible (YSQL) and Cassandra-compatible (YCQL) APIs |
| TiDB | Stateless SQL layer + TiKV (Raft, RocksDB) + TiFlash (columnar) | Snapshot isolation / RC | MySQL-compatible, HTAP |
| Amazon Aurora | Shared, distributed storage layer; compute scales separately | ACID (single writer) | Storage replicated 6 ways across 3 AZs |

### SQL databases adopting NoSQL features
- **PostgreSQL JSONB** with GIN indexes — a capable document store inside a relational DB.
- MySQL JSON type and the **X DevAPI** document store.
- **Citus** (Postgres) and **Vitess** (MySQL) for horizontal sharding.

### NoSQL databases adopting SQL features
- MongoDB: multi-document ACID transactions, `$lookup` joins, schema validation, SQL interfaces via connectors.
- Cassandra: CQL (SQL-like syntax), lightweight transactions, and work on general-purpose ACID transactions (Accord protocol, CEP-15).
- DynamoDB: PartiQL (SQL-compatible query language), ACID transactions.
- Couchbase: **SQL++ (N1QL)** — SQL for JSON with joins.

```mermaid
quadrantChart
  title Positioning (illustrative)
  x-axis Flexible schema --> Strict schema
  y-axis Single node --> Horizontally scalable
  quadrant-1 Distributed SQL
  quadrant-2 Distributed NoSQL
  quadrant-3 Embedded / flexible
  quadrant-4 Classic RDBMS
  Cassandra: [0.25, 0.9]
  DynamoDB: [0.2, 0.95]
  MongoDB: [0.3, 0.7]
  Redis: [0.15, 0.55]
  CockroachDB: [0.85, 0.85]
  Spanner: [0.9, 0.95]
  PostgreSQL: [0.8, 0.3]
  MySQL: [0.75, 0.35]
  SQLite: [0.7, 0.05]
```

---

## 14. Operational Considerations

| Concern | SQL | NoSQL |
|---|---|---|
| Backups | Mature: PITR from WAL archives, logical dumps | Varies: snapshots per node (Cassandra), managed backups (Atlas, DynamoDB PITR) |
| Schema migrations | Planned, versioned (Flyway, Liquibase, Alembic) | Code handles multiple document versions; background backfills |
| Monitoring | Query plans (`EXPLAIN ANALYZE`), lock waits, bloat/vacuum (Postgres) | Partition hotspots, compaction backlog, tombstones, replication lag |
| Failure handling | Failover of the primary (Patroni, RDS Multi-AZ) | Built-in: nodes fail without downtime when the replication factor allows |
| Skills & hiring | SQL is universal | Product-specific expertise |
| Analytics / BI | Direct SQL connections to BI tools | Often requires ETL to a warehouse |
| Cost profile | Licensing (commercial) or ops cost; vertical hardware gets expensive | Commodity nodes; managed services priced per request/throughput (DynamoDB RCU/WCU) |
| Vendor lock-in | Low (standard SQL, portable) | Higher (proprietary APIs, especially managed services) |

---

## 15. Use-Case Fit

| Use case | Better fit | Why |
|---|---|---|
| Banking, payments, ledgers | **SQL** / Distributed SQL | Multi-row ACID, constraints, auditability |
| ERP, CRM, inventory | **SQL** | Highly relational data, complex reporting |
| E-commerce catalog | **Document** | Products vary in attributes |
| Shopping cart / sessions | **Key-value** | Simple key access, high throughput, TTL |
| Caching layer | **Key-value (Redis)** | In-memory speed |
| IoT / time-series ingestion | **Wide-column** or time-series DB | Huge sequential write volume |
| Messaging / chat history | **Wide-column** | Partition by conversation, cluster by time |
| Social graph, recommendations | **Graph** | Multi-hop relationship queries |
| Fraud ring detection | **Graph** | Pattern matching across connected entities |
| Full-text / log search | **Search engine** | Inverted indexes, relevance scoring |
| Content management / CMS | **Document** | Nested, evolving content |
| Real-time leaderboards | **Key-value (Redis sorted sets)** | O(log N) ranked operations |
| Analytics / data warehouse | **Columnar SQL** | Scans and aggregations over billions of rows |
| Global multi-region OLTP with strong consistency | **Distributed SQL** (Spanner, CockroachDB) | ACID + horizontal and geographic scale |
| AI semantic search / RAG | **Vector DB** or pgvector | ANN search over embeddings |

> [!tip] Polyglot persistence
> Large systems often use several stores together, e.g. **Postgres** (system of record) + **Redis** (cache) + **Elasticsearch** (search) + a **warehouse** (analytics), kept in sync with change data capture (Debezium/Kafka). This adds operational complexity, so only do it when the workload justifies it.

---

## 16. Decision Guide

```mermaid
flowchart TD
  A[Start: new workload] --> B{Need multi-entity ACID<br/>and strong integrity?}
  B -->|Yes| C{Fits on one primary<br/>for the foreseeable future?}
  C -->|Yes| PG[Relational DB<br/>PostgreSQL / MySQL]
  C -->|No| DS[Distributed SQL<br/>CockroachDB / Spanner / Yugabyte / TiDB]
  B -->|No / limited| D{Dominant access pattern?}
  D -->|Lookup by key, ultra-low latency| KV[Key-value<br/>Redis / DynamoDB]
  D -->|Flexible nested records, rich queries| DOC[Document<br/>MongoDB / Couchbase]
  D -->|Massive writes, time-ordered, query by partition| WC[Wide-column<br/>Cassandra / ScyllaDB]
  D -->|Deep relationship traversal| GR[Graph<br/>Neo4j / Neptune]
  D -->|Full-text search| SE[Search<br/>Elasticsearch / OpenSearch]
```

### Checklist questions
| Question | Points toward SQL if… | Points toward NoSQL if… |
|---|---|---|
| How structured is the data? | Uniform, well understood | Varied, evolving, nested |
| How relational is it? | Many relationships, ad-hoc joins | Mostly self-contained aggregates |
| Are query patterns known? | Unknown / ad-hoc / reporting | Known, stable, high-volume |
| Transaction needs? | Multi-entity invariants | Single-entity atomicity is enough |
| Scale? | Fits on one large node (most apps!) | Beyond one node in writes or data volume |
| Consistency vs latency? | Correctness first | Availability & latency first |
| Geography? | Single region | Multi-region active-active |
| Team skills? | SQL expertise | Expertise in the specific NoSQL product |

> [!quote] Pragmatic default
> For most new applications, a single well-tuned **PostgreSQL** instance (with JSONB for flexible parts) goes much further than people expect. Reach for a specialized NoSQL store when a *specific, measured* need (write scale, latency, data shape, global availability) justifies it.

---

## 17. Common Misconceptions

| Myth | Reality |
|---|---|
| "NoSQL means no SQL." | It is usually read as "**Not Only SQL**"; many NoSQL systems have SQL-like languages (CQL, PartiQL, SQL++). |
| "NoSQL has no schema." | There is always a schema — it lives in the application instead of the database. |
| "NoSQL can't do transactions." | MongoDB, DynamoDB, Couchbase and Neo4j support ACID transactions (with scope limits). |
| "SQL doesn't scale." | Sharded MySQL (Vitess) runs at very large scale (it began at YouTube); distributed SQL scales horizontally. |
| "NoSQL is always faster." | It is faster *for the access patterns it was modeled for*; ad-hoc queries can be slower or impossible. |
| "CAP means pick any 2." | You choose C or A only *during a partition*; PACELC describes normal operation. |
| "Eventual consistency means data is wrong." | It means replicas may lag briefly; with quorums you can tune it to strong. |

---

## 18. Glossary

| Term | Definition |
|---|---|
| **ACID** | Atomicity, Consistency, Isolation, Durability |
| **BASE** | Basically Available, Soft state, Eventually consistent |
| **MVCC** | Multi-Version Concurrency Control — readers see snapshots without blocking writers |
| **WAL** | Write-Ahead Log — changes are logged before being applied |
| **2PL** | Two-Phase Locking — lock-based serializability protocol |
| **2PC** | Two-Phase Commit — atomic commit protocol across nodes |
| **LSM-tree** | Log-Structured Merge tree — write-optimized storage built from memtables and SSTables |
| **SSTable** | Sorted String Table — immutable sorted on-disk file |
| **Compaction** | Merging SSTables to reclaim space and speed up reads |
| **Tombstone** | Marker recording a delete in an LSM/replicated system |
| **Sharding / Partitioning** | Splitting data across nodes by key |
| **Replication factor (RF)** | Number of copies of each piece of data |
| **Quorum** | Minimum number of replicas that must acknowledge an operation |
| **Raft / Paxos** | Consensus algorithms for agreement among replicas |
| **Read repair / anti-entropy** | Mechanisms that reconcile divergent replicas |
| **CRDT** | Conflict-free Replicated Data Type — merges concurrent updates automatically |
| **OLTP / OLAP** | Transactional processing vs analytical processing |
| **HTAP** | Hybrid transactional/analytical processing |
| **Denormalization** | Intentionally duplicating data to optimize reads |
| **Partition key** | Attribute that decides which node stores a record |
| **Clustering key** | Attribute that orders rows within a partition (Cassandra) |
| **GSI / LSI** | DynamoDB Global / Local Secondary Index |

---

## References & Further Reading
- Martin Kleppmann — *Designing Data-Intensive Applications* (O'Reilly) — chapters on data models, storage engines, replication, partitioning, transactions, consistency.
- E.F. Codd — "A Relational Model of Data for Large Shared Data Banks" (1970).
- DeCandia et al. — "Dynamo: Amazon's Highly Available Key-value Store" (SOSP 2007).
- Chang et al. — "Bigtable: A Distributed Storage System for Structured Data" (OSDI 2006).
- Corbett et al. — "Spanner: Google's Globally-Distributed Database" (OSDI 2012).
- Gilbert & Lynch — "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services" (2002).
- Daniel Abadi — "Consistency Tradeoffs in Modern Distributed Database System Design" (IEEE Computer, 2012) — PACELC.
- O'Neil et al. — "The Log-Structured Merge-Tree (LSM-Tree)" (1996).
- Rick Houlihan / Alex DeBrie — *The DynamoDB Book* — single-table design.
- Official docs: PostgreSQL, MongoDB, Apache Cassandra, Redis, Neo4j, CockroachDB.

## Related
- [[Templates/Project Template]]

## LihFolk References
- [[DataStore Fundamentals]]
- [[MemoryStore Service]]
