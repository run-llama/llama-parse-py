# Shared Types

```python
from llama_cloud.types import (
    CloudAstraDBVectorStore,
    CloudAzStorageBlobDataSource,
    CloudAzureAISearchVectorStore,
    CloudBoxDataSource,
    CloudConfluenceDataSource,
    CloudGoogleDriveDataSource,
    CloudJiraDataSource,
    CloudJiraDataSourceV2,
    CloudMilvusVectorStore,
    CloudMongoDBAtlasVectorSearch,
    CloudNotionPageDataSource,
    CloudOneDriveDataSource,
    CloudPineconeVectorStore,
    CloudPostgresVectorStore,
    CloudQdrantVectorStore,
    CloudS3DataSource,
    CloudSharepointDataSource,
    CloudSlackDataSource,
    FailureHandlingConfig,
    PgVectorHnswSettings,
)
```

# Files

Types:

```python
from llama_cloud.types import (
    File,
    PresignedURL,
    FileCreateResponse,
    FileRetrieveResponse,
    FileListResponse,
    FileQueryResponse,
)
```

Methods:

- <code title="post /api/v1/beta/files">client.files.<a href="./src/llama_cloud/resources/files.py">create</a>(\*\*<a href="src/llama_cloud/types/file_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/file_create_response.py">FileCreateResponse</a></code>
- <code title="get /api/v1/beta/files/{file_id}">client.files.<a href="./src/llama_cloud/resources/files.py">retrieve</a>(file_id, \*\*<a href="src/llama_cloud/types/file_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/file_retrieve_response.py">FileRetrieveResponse</a></code>
- <code title="get /api/v1/beta/files">client.files.<a href="./src/llama_cloud/resources/files.py">list</a>(\*\*<a href="src/llama_cloud/types/file_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/file_list_response.py">SyncPaginatedCursor[FileListResponse]</a></code>
- <code title="delete /api/v1/beta/files/{file_id}">client.files.<a href="./src/llama_cloud/resources/files.py">delete</a>(file_id, \*\*<a href="src/llama_cloud/types/file_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/beta/files/{file_id}/content">client.files.<a href="./src/llama_cloud/resources/files.py">content</a>(file_id, \*\*<a href="src/llama_cloud/types/file_content_params.py">params</a>) -> <a href="./src/llama_cloud/types/presigned_url.py">PresignedURL</a></code>
- <code title="post /api/v1/beta/files/query">client.files.<a href="./src/llama_cloud/resources/files.py">query</a>(\*\*<a href="src/llama_cloud/types/file_query_params.py">params</a>) -> <a href="./src/llama_cloud/types/file_query_response.py">FileQueryResponse</a></code>

# Split

Types:

```python
from llama_cloud.types import (
    SplitCreateResponse,
    SplitListResponse,
    SplitCancelResponse,
    SplitGetResponse,
    SplitGetCompletionResponse,
)
```

Methods:

- <code title="post /api/v1/split/jobs">client.split.<a href="./src/llama_cloud/resources/split.py">create</a>(\*\*<a href="src/llama_cloud/types/split_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/split_create_response.py">SplitCreateResponse</a></code>
- <code title="get /api/v1/split/jobs">client.split.<a href="./src/llama_cloud/resources/split.py">list</a>(\*\*<a href="src/llama_cloud/types/split_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/split_list_response.py">SyncPaginatedCursor[SplitListResponse]</a></code>
- <code title="delete /api/v1/split/jobs/{split_job_id}">client.split.<a href="./src/llama_cloud/resources/split.py">delete</a>(split_job_id, \*\*<a href="src/llama_cloud/types/split_delete_params.py">params</a>) -> object</code>
- <code title="post /api/v1/split/jobs/{split_job_id}/cancel">client.split.<a href="./src/llama_cloud/resources/split.py">cancel</a>(split_job_id, \*\*<a href="src/llama_cloud/types/split_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/split_cancel_response.py">SplitCancelResponse</a></code>
- <code title="get /api/v1/split/jobs/{split_job_id}">client.split.<a href="./src/llama_cloud/resources/split.py">get</a>(split_job_id, \*\*<a href="src/llama_cloud/types/split_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/split_get_response.py">SplitGetResponse</a></code>
- <code title="get /api/v1/split/jobs/{split_job_id}/completion">client.split.<a href="./src/llama_cloud/resources/split.py">get_completion</a>(split_job_id, \*\*<a href="src/llama_cloud/types/split_get_completion_params.py">params</a>) -> <a href="./src/llama_cloud/types/split_get_completion_response.py">SplitGetCompletionResponse</a></code>

# Parsing

Types:

```python
from llama_cloud.types import (
    BBox,
    CodeItem,
    FailPageMode,
    FooterItem,
    Form,
    FormField,
    FormListItem,
    FormListTextItem,
    FormSection,
    FormTable,
    FormTableCellItems,
    FormText,
    HeaderItem,
    HeadingItem,
    ImageItem,
    LinkItem,
    ListItem,
    LlamaParseSupportedFileExtensions,
    ParsingJob,
    ParsingLanguages,
    ParsingMode,
    StatusEnum,
    TableItem,
    TextItem,
    ParsingCreateResponse,
    ParsingListResponse,
    ParsingDeleteResponse,
    ParsingCancelResponse,
    ParsingGetResponse,
    ParsingGetCompletionResponse,
    ParsingListVersionsResponse,
)
```

Methods:

- <code title="post /api/v2/parse">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">create</a>(\*\*<a href="src/llama_cloud/types/parsing_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_create_response.py">ParsingCreateResponse</a></code>
- <code title="get /api/v2/parse">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">list</a>(\*\*<a href="src/llama_cloud/types/parsing_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_list_response.py">SyncPaginatedCursor[ParsingListResponse]</a></code>
- <code title="delete /api/v2/parse/{job_id}">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">delete</a>(job_id, \*\*<a href="src/llama_cloud/types/parsing_delete_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_delete_response.py">ParsingDeleteResponse</a></code>
- <code title="post /api/v2/parse/{job_id}/cancel">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">cancel</a>(job_id, \*\*<a href="src/llama_cloud/types/parsing_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_cancel_response.py">ParsingCancelResponse</a></code>
- <code title="get /api/v2/parse/{job_id}">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">get</a>(job_id, \*\*<a href="src/llama_cloud/types/parsing_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_get_response.py">ParsingGetResponse</a></code>
- <code title="get /api/v2/parse/{job_id}/completion">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">get_completion</a>(job_id, \*\*<a href="src/llama_cloud/types/parsing_get_completion_params.py">params</a>) -> <a href="./src/llama_cloud/types/parsing_get_completion_response.py">ParsingGetCompletionResponse</a></code>
- <code title="get /api/v2/parse/versions">client.parsing.<a href="./src/llama_cloud/resources/parsing.py">list_versions</a>() -> <a href="./src/llama_cloud/types/parsing_list_versions_response.py">ParsingListVersionsResponse</a></code>

# Extract

Types:

```python
from llama_cloud.types import (
    ExtractConfiguration,
    ExtractJobMetadata,
    ExtractJobUsage,
    ExtractV2Job,
    ExtractV2JobCreate,
    ExtractV2JobQueryResponse,
    ExtractV2SchemaGenerateRequest,
    ExtractV2SchemaValidateRequest,
    ExtractV2SchemaValidateResponse,
    ExtractedFieldMetadata,
)
```

Methods:

- <code title="post /api/v2/extract">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">create</a>(\*\*<a href="src/llama_cloud/types/extract_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_job.py">ExtractV2Job</a></code>
- <code title="get /api/v2/extract">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">list</a>(\*\*<a href="src/llama_cloud/types/extract_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_job.py">SyncPaginatedCursor[ExtractV2Job]</a></code>
- <code title="delete /api/v2/extract/{job_id}">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">delete</a>(job_id, \*\*<a href="src/llama_cloud/types/extract_delete_params.py">params</a>) -> object</code>
- <code title="post /api/v2/extract/{job_id}/cancel">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">cancel</a>(job_id, \*\*<a href="src/llama_cloud/types/extract_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_job.py">ExtractV2Job</a></code>
- <code title="post /api/v2/extract/schema/generate">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">generate_schema</a>(\*\*<a href="src/llama_cloud/types/extract_generate_schema_params.py">params</a>) -> <a href="./src/llama_cloud/types/configuration_create.py">ConfigurationCreate</a></code>
- <code title="get /api/v2/extract/{job_id}">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">get</a>(job_id, \*\*<a href="src/llama_cloud/types/extract_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_job.py">ExtractV2Job</a></code>
- <code title="get /api/v2/extract/{job_id}/completion">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">get_completion</a>(job_id, \*\*<a href="src/llama_cloud/types/extract_get_completion_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_job.py">ExtractV2Job</a></code>
- <code title="post /api/v2/extract/schema/validation">client.extract.<a href="./src/llama_cloud/resources/extract/extract.py">validate_schema</a>(\*\*<a href="src/llama_cloud/types/extract_validate_schema_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_v2_schema_validate_response.py">ExtractV2SchemaValidateResponse</a></code>

## Review

Types:

```python
from llama_cloud.types.extract import ExtractReview, ExtractReviewEvent
```

Methods:

- <code title="post /api/v2/extract/{job_id}/review">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">create</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>
- <code title="post /api/v2/extract/{job_id}/review/approve">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">approve</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_approve_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>
- <code title="post /api/v2/extract/{job_id}/review/fields">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">change_fields</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_change_fields_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>
- <code title="get /api/v2/extract/{job_id}/review">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">get</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>
- <code title="get /api/v2/extract/{job_id}/review/events">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">list_events</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_list_events_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review_event.py">SyncPaginatedCursor[ExtractReviewEvent]</a></code>
- <code title="post /api/v2/extract/{job_id}/review/reject">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">reject</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_reject_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>
- <code title="post /api/v2/extract/{job_id}/review/reopen">client.extract.review.<a href="./src/llama_cloud/resources/extract/review.py">reopen</a>(job_id, \*\*<a href="src/llama_cloud/types/extract/review_reopen_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract/extract_review.py">ExtractReview</a></code>

# Batches

Types:

```python
from llama_cloud.types import (
    BatchCreateResponse,
    BatchListResponse,
    BatchCancelResponse,
    BatchGetResponse,
)
```

Methods:

- <code title="post /api/v2/batches">client.batches.<a href="./src/llama_cloud/resources/batches.py">create</a>(\*\*<a href="src/llama_cloud/types/batch_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/batch_create_response.py">BatchCreateResponse</a></code>
- <code title="get /api/v2/batches">client.batches.<a href="./src/llama_cloud/resources/batches.py">list</a>(\*\*<a href="src/llama_cloud/types/batch_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/batch_list_response.py">SyncPaginatedCursor[BatchListResponse]</a></code>
- <code title="post /api/v2/batches/{batch_id}/cancel">client.batches.<a href="./src/llama_cloud/resources/batches.py">cancel</a>(batch_id, \*\*<a href="src/llama_cloud/types/batch_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/batch_cancel_response.py">BatchCancelResponse</a></code>
- <code title="get /api/v2/batches/{batch_id}">client.batches.<a href="./src/llama_cloud/resources/batches.py">get</a>(batch_id, \*\*<a href="src/llama_cloud/types/batch_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/batch_get_response.py">BatchGetResponse</a></code>

# Classify

Types:

```python
from llama_cloud.types import (
    ClassifyConfiguration,
    ClassifyCreateRequest,
    ClassifyResult,
    ClassifyCreateResponse,
    ClassifyListResponse,
    ClassifyDeleteResponse,
    ClassifyCancelResponse,
    ClassifyGetResponse,
    ClassifyGetCompletionResponse,
)
```

Methods:

- <code title="post /api/v2/classify">client.classify.<a href="./src/llama_cloud/resources/classify.py">create</a>(\*\*<a href="src/llama_cloud/types/classify_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_create_response.py">ClassifyCreateResponse</a></code>
- <code title="get /api/v2/classify">client.classify.<a href="./src/llama_cloud/resources/classify.py">list</a>(\*\*<a href="src/llama_cloud/types/classify_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_list_response.py">SyncPaginatedCursor[ClassifyListResponse]</a></code>
- <code title="delete /api/v2/classify/{job_id}">client.classify.<a href="./src/llama_cloud/resources/classify.py">delete</a>(job_id, \*\*<a href="src/llama_cloud/types/classify_delete_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_delete_response.py">ClassifyDeleteResponse</a></code>
- <code title="post /api/v2/classify/{job_id}/cancel">client.classify.<a href="./src/llama_cloud/resources/classify.py">cancel</a>(job_id, \*\*<a href="src/llama_cloud/types/classify_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_cancel_response.py">ClassifyCancelResponse</a></code>
- <code title="get /api/v2/classify/{job_id}">client.classify.<a href="./src/llama_cloud/resources/classify.py">get</a>(job_id, \*\*<a href="src/llama_cloud/types/classify_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_get_response.py">ClassifyGetResponse</a></code>
- <code title="get /api/v2/classify/{job_id}/completion">client.classify.<a href="./src/llama_cloud/resources/classify.py">get_completion</a>(job_id, \*\*<a href="src/llama_cloud/types/classify_get_completion_params.py">params</a>) -> <a href="./src/llama_cloud/types/classify_get_completion_response.py">ClassifyGetCompletionResponse</a></code>

# Configurations

Types:

```python
from llama_cloud.types import (
    ClassifyV2Parameters,
    ConfigurationCreate,
    ConfigurationResponse,
    ExtractV2Parameters,
    ParseV2Parameters,
    SplitV1Parameters,
    UntypedParameters,
)
```

Methods:

- <code title="post /api/v1/beta/configurations">client.configurations.<a href="./src/llama_cloud/resources/configurations.py">create</a>(\*\*<a href="src/llama_cloud/types/configuration_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/configuration_response.py">ConfigurationResponse</a></code>
- <code title="get /api/v1/beta/configurations/{config_id}">client.configurations.<a href="./src/llama_cloud/resources/configurations.py">retrieve</a>(config_id, \*\*<a href="src/llama_cloud/types/configuration_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/configuration_response.py">ConfigurationResponse</a></code>
- <code title="put /api/v1/beta/configurations/{config_id}">client.configurations.<a href="./src/llama_cloud/resources/configurations.py">update</a>(config_id, \*\*<a href="src/llama_cloud/types/configuration_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/configuration_response.py">ConfigurationResponse</a></code>
- <code title="get /api/v1/beta/configurations">client.configurations.<a href="./src/llama_cloud/resources/configurations.py">list</a>(\*\*<a href="src/llama_cloud/types/configuration_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/configuration_response.py">SyncPaginatedCursor[ConfigurationResponse]</a></code>
- <code title="delete /api/v1/beta/configurations/{config_id}">client.configurations.<a href="./src/llama_cloud/resources/configurations.py">delete</a>(config_id, \*\*<a href="src/llama_cloud/types/configuration_delete_params.py">params</a>) -> None</code>

# WebhookConfigs

Types:

```python
from llama_cloud.types import WebhookConfigCreate, WebhookConfigResponse, WebhookConfigListResponse
```

Methods:

- <code title="post /api/v1/beta/webhook-configs">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">create</a>(\*\*<a href="src/llama_cloud/types/webhook_config_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/webhook_config_response.py">WebhookConfigResponse</a></code>
- <code title="get /api/v1/beta/webhook-configs/{config_id}">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">retrieve</a>(config_id, \*\*<a href="src/llama_cloud/types/webhook_config_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/webhook_config_response.py">WebhookConfigResponse</a></code>
- <code title="put /api/v1/beta/webhook-configs/{config_id}">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">update</a>(config_id, \*\*<a href="src/llama_cloud/types/webhook_config_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/webhook_config_response.py">WebhookConfigResponse</a></code>
- <code title="get /api/v1/beta/webhook-configs">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">list</a>(\*\*<a href="src/llama_cloud/types/webhook_config_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/webhook_config_list_response.py">WebhookConfigListResponse</a></code>
- <code title="delete /api/v1/beta/webhook-configs/{config_id}">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">delete</a>(config_id, \*\*<a href="src/llama_cloud/types/webhook_config_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v2/webhook-configs">client.webhook_configs.<a href="./src/llama_cloud/resources/webhook_configs.py">list_paginated</a>(\*\*<a href="src/llama_cloud/types/webhook_config_list_paginated_params.py">params</a>) -> <a href="./src/llama_cloud/types/webhook_config_response.py">SyncPaginatedCursor[WebhookConfigResponse]</a></code>

# Projects

Types:

```python
from llama_cloud.types import Project, ProjectListResponse
```

Methods:

- <code title="get /api/v1/projects">client.projects.<a href="./src/llama_cloud/resources/projects.py">list</a>(\*\*<a href="src/llama_cloud/types/project_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/project_list_response.py">ProjectListResponse</a></code>
- <code title="get /api/v1/projects/{project_id}">client.projects.<a href="./src/llama_cloud/resources/projects.py">get</a>(project_id, \*\*<a href="src/llama_cloud/types/project_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/project.py">Project</a></code>

# V2Projects

Types:

```python
from llama_cloud.types import V2ProjectListResponse, V2ProjectGetResponse
```

Methods:

- <code title="get /api/v2/projects">client.v2_projects.<a href="./src/llama_cloud/resources/v2_projects.py">list</a>(\*\*<a href="src/llama_cloud/types/v2_project_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/v2_project_list_response.py">SyncPaginatedCursor[V2ProjectListResponse]</a></code>
- <code title="get /api/v2/projects/{project_id}">client.v2_projects.<a href="./src/llama_cloud/resources/v2_projects.py">get</a>(project_id, \*\*<a href="src/llama_cloud/types/v2_project_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/v2_project_get_response.py">V2ProjectGetResponse</a></code>

# Organizations

## Users

Types:

```python
from llama_cloud.types.organizations import MemberAccess
```

Methods:

- <code title="put /api/v2/organizations/{organization_id}/users/{user_id}/access">client.organizations.users.<a href="./src/llama_cloud/resources/organizations/users.py">set_access</a>(user_id, \*, organization_id, \*\*<a href="src/llama_cloud/types/organizations/user_set_access_params.py">params</a>) -> <a href="./src/llama_cloud/types/organizations/member_access.py">MemberAccess</a></code>

## Grants

Types:

```python
from llama_cloud.types.organizations import (
    Grant,
    InvitePrincipal,
    OrganizationScope,
    ProjectScope,
    UserPrincipal,
)
```

Methods:

- <code title="post /api/v2/organizations/{organization_id}/grants">client.organizations.grants.<a href="./src/llama_cloud/resources/organizations/grants.py">create</a>(organization_id, \*\*<a href="src/llama_cloud/types/organizations/grant_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/organizations/grant.py">Grant</a></code>
- <code title="put /api/v2/organizations/{organization_id}/grants/{grant_id}">client.organizations.grants.<a href="./src/llama_cloud/resources/organizations/grants.py">update</a>(grant_id, \*, organization_id, \*\*<a href="src/llama_cloud/types/organizations/grant_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/organizations/grant.py">Grant</a></code>
- <code title="get /api/v2/organizations/{organization_id}/grants">client.organizations.grants.<a href="./src/llama_cloud/resources/organizations/grants.py">list</a>(organization_id, \*\*<a href="src/llama_cloud/types/organizations/grant_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/organizations/grant.py">SyncPaginatedCursor[Grant]</a></code>
- <code title="delete /api/v2/organizations/{organization_id}/grants/{grant_id}">client.organizations.grants.<a href="./src/llama_cloud/resources/organizations/grants.py">delete</a>(grant_id, \*, organization_id) -> None</code>

# Roles

Types:

```python
from llama_cloud.types import RoleDefinition, RoleListResponse
```

Methods:

- <code title="get /api/v2/roles">client.roles.<a href="./src/llama_cloud/resources/roles.py">list</a>() -> <a href="./src/llama_cloud/types/role_list_response.py">RoleListResponse</a></code>

# DataSinks

Types:

```python
from llama_cloud.types import DataSink, DataSinkListResponse
```

Methods:

- <code title="post /api/v1/data-sinks">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">create</a>(\*\*<a href="src/llama_cloud/types/data_sink_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_sink.py">DataSink</a></code>
- <code title="put /api/v1/data-sinks/{data_sink_id}">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">update</a>(data_sink_id, \*\*<a href="src/llama_cloud/types/data_sink_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_sink.py">DataSink</a></code>
- <code title="get /api/v1/data-sinks">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">list</a>(\*\*<a href="src/llama_cloud/types/data_sink_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_sink_list_response.py">DataSinkListResponse</a></code>
- <code title="delete /api/v1/data-sinks/{data_sink_id}">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">delete</a>(data_sink_id, \*\*<a href="src/llama_cloud/types/data_sink_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/data-sinks/{data_sink_id}">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">get</a>(data_sink_id, \*\*<a href="src/llama_cloud/types/data_sink_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_sink.py">DataSink</a></code>
- <code title="get /api/v1/beta/data-sinks">client.data_sinks.<a href="./src/llama_cloud/resources/data_sinks.py">list_paginated</a>(\*\*<a href="src/llama_cloud/types/data_sink_list_paginated_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_sink.py">SyncPaginatedCursor[DataSink]</a></code>

# ExtractionAgents

Types:

```python
from llama_cloud.types import ExtractAgent
```

Methods:

- <code title="get /api/v1/beta/extraction-agents">client.extraction_agents.<a href="./src/llama_cloud/resources/extraction_agents.py">list</a>(\*\*<a href="src/llama_cloud/types/extraction_agent_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/extract_agent.py">SyncPaginatedCursor[ExtractAgent]</a></code>

# DataSources

Types:

```python
from llama_cloud.types import DataSource, DataSourceReaderVersionMetadata, DataSourceListResponse
```

Methods:

- <code title="post /api/v1/data-sources">client.data_sources.<a href="./src/llama_cloud/resources/data_sources.py">create</a>(\*\*<a href="src/llama_cloud/types/data_source_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_source.py">DataSource</a></code>
- <code title="put /api/v1/data-sources/{data_source_id}">client.data_sources.<a href="./src/llama_cloud/resources/data_sources.py">update</a>(data_source_id, \*\*<a href="src/llama_cloud/types/data_source_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_source.py">DataSource</a></code>
- <code title="get /api/v1/data-sources">client.data_sources.<a href="./src/llama_cloud/resources/data_sources.py">list</a>(\*\*<a href="src/llama_cloud/types/data_source_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_source_list_response.py">DataSourceListResponse</a></code>
- <code title="delete /api/v1/data-sources/{data_source_id}">client.data_sources.<a href="./src/llama_cloud/resources/data_sources.py">delete</a>(data_source_id, \*\*<a href="src/llama_cloud/types/data_source_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/data-sources/{data_source_id}">client.data_sources.<a href="./src/llama_cloud/resources/data_sources.py">get</a>(data_source_id, \*\*<a href="src/llama_cloud/types/data_source_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/data_source.py">DataSource</a></code>

# Pipelines

Types:

```python
from llama_cloud.types import (
    AdvancedModeTransformConfig,
    AutoTransformConfig,
    AzureOpenAIEmbedding,
    AzureOpenAIEmbeddingConfig,
    BedrockEmbedding,
    BedrockEmbeddingConfig,
    CohereEmbedding,
    CohereEmbeddingConfig,
    DataSinkCreate,
    GeminiEmbedding,
    GeminiEmbeddingConfig,
    HuggingFaceInferenceAPIEmbedding,
    HuggingFaceInferenceAPIEmbeddingConfig,
    LlamaParseParameters,
    LlmParameters,
    ManagedIngestionStatusResponse,
    MessageRole,
    MetadataFilters,
    OpenAIEmbedding,
    OpenAIEmbeddingConfig,
    PageFigureNodeWithScore,
    PageScreenshotNodeWithScore,
    Pipeline,
    PipelineCreate,
    PipelineListItem,
    PipelineMetadataConfig,
    PipelineType,
    PresetRetrievalParams,
    RetrievalMode,
    SparseModelConfig,
    VertexAIEmbeddingConfig,
    VertexTextEmbedding,
    PipelineRetrieveResponse,
    PipelineListResponse,
    PipelineListPaginatedResponse,
)
```

Methods:

- <code title="post /api/v1/pipelines">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">create</a>(\*\*<a href="src/llama_cloud/types/pipeline_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>
- <code title="post /api/v1/pipelines/{pipeline_id}/retrieve">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">retrieve</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipeline_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline_retrieve_response.py">PipelineRetrieveResponse</a></code>
- <code title="put /api/v1/pipelines/{pipeline_id}">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">update</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipeline_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>
- <code title="get /api/v1/pipelines">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">list</a>(\*\*<a href="src/llama_cloud/types/pipeline_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline_list_response.py">PipelineListResponse</a></code>
- <code title="delete /api/v1/pipelines/{pipeline_id}">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">delete</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipeline_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/pipelines/{pipeline_id}">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">get</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipeline_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/status">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">get_status</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipeline_get_status_params.py">params</a>) -> <a href="./src/llama_cloud/types/managed_ingestion_status_response.py">ManagedIngestionStatusResponse</a></code>
- <code title="get /api/v2/pipelines">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">list_paginated</a>(\*\*<a href="src/llama_cloud/types/pipeline_list_paginated_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline_list_paginated_response.py">SyncPaginatedCursor[PipelineListPaginatedResponse]</a></code>
- <code title="put /api/v1/pipelines">client.pipelines.<a href="./src/llama_cloud/resources/pipelines/pipelines.py">upsert</a>(\*\*<a href="src/llama_cloud/types/pipeline_upsert_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>

## Sync

Methods:

- <code title="post /api/v1/pipelines/{pipeline_id}/sync">client.pipelines.sync.<a href="./src/llama_cloud/resources/pipelines/sync.py">create</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/sync_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>
- <code title="post /api/v1/pipelines/{pipeline_id}/sync/cancel">client.pipelines.sync.<a href="./src/llama_cloud/resources/pipelines/sync.py">cancel</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/sync_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>

## DataSources

Types:

```python
from llama_cloud.types.pipelines import (
    PipelineDataSource,
    DataSourceGetDataSourcesResponse,
    DataSourceUpdateDataSourcesResponse,
)
```

Methods:

- <code title="put /api/v1/pipelines/{pipeline_id}/data-sources/{data_source_id}">client.pipelines.data_sources.<a href="./src/llama_cloud/resources/pipelines/data_sources.py">update</a>(data_source_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/data_source_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/pipeline_data_source.py">PipelineDataSource</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/data-sources">client.pipelines.data_sources.<a href="./src/llama_cloud/resources/pipelines/data_sources.py">get_data_sources</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/data_source_get_data_sources_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/data_source_get_data_sources_response.py">DataSourceGetDataSourcesResponse</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/data-sources/{data_source_id}/status">client.pipelines.data_sources.<a href="./src/llama_cloud/resources/pipelines/data_sources.py">get_status</a>(data_source_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/data_source_get_status_params.py">params</a>) -> <a href="./src/llama_cloud/types/managed_ingestion_status_response.py">ManagedIngestionStatusResponse</a></code>
- <code title="post /api/v1/pipelines/{pipeline_id}/data-sources/{data_source_id}/sync">client.pipelines.data_sources.<a href="./src/llama_cloud/resources/pipelines/data_sources.py">sync</a>(data_source_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/data_source_sync_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipeline.py">Pipeline</a></code>
- <code title="put /api/v1/pipelines/{pipeline_id}/data-sources">client.pipelines.data_sources.<a href="./src/llama_cloud/resources/pipelines/data_sources.py">update_data_sources</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/data_source_update_data_sources_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/data_source_update_data_sources_response.py">DataSourceUpdateDataSourcesResponse</a></code>

## Images

Types:

```python
from llama_cloud.types.pipelines import (
    ImageListPageFiguresResponse,
    ImageListPageScreenshotsResponse,
)
```

Methods:

- <code title="get /api/v1/files/{id}/page-figures/{page_index}/{figure_name}">client.pipelines.images.<a href="./src/llama_cloud/resources/pipelines/images.py">get_page_figure</a>(figure_name, \*, id, page_index, \*\*<a href="src/llama_cloud/types/pipelines/image_get_page_figure_params.py">params</a>) -> object</code>
- <code title="get /api/v1/files/{id}/page_screenshots/{page_index}">client.pipelines.images.<a href="./src/llama_cloud/resources/pipelines/images.py">get_page_screenshot</a>(page_index, \*, id, \*\*<a href="src/llama_cloud/types/pipelines/image_get_page_screenshot_params.py">params</a>) -> object</code>
- <code title="get /api/v1/files/{id}/page-figures">client.pipelines.images.<a href="./src/llama_cloud/resources/pipelines/images.py">list_page_figures</a>(id, \*\*<a href="src/llama_cloud/types/pipelines/image_list_page_figures_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/image_list_page_figures_response.py">ImageListPageFiguresResponse</a></code>
- <code title="get /api/v1/files/{id}/page_screenshots">client.pipelines.images.<a href="./src/llama_cloud/resources/pipelines/images.py">list_page_screenshots</a>(id, \*\*<a href="src/llama_cloud/types/pipelines/image_list_page_screenshots_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/image_list_page_screenshots_response.py">ImageListPageScreenshotsResponse</a></code>

## Files

Types:

```python
from llama_cloud.types.pipelines import (
    PipelineFile,
    FileCreateResponse,
    FileGetStatusCountsResponse,
)
```

Methods:

- <code title="put /api/v1/pipelines/{pipeline_id}/files">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">create</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/file_create_response.py">FileCreateResponse</a></code>
- <code title="put /api/v1/pipelines/{pipeline_id}/files/{file_id}">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">update</a>(file_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/pipeline_file.py">PipelineFile</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/files2">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">list</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/pipeline_file.py">SyncPaginatedPipelineFiles[PipelineFile]</a></code>
- <code title="delete /api/v1/pipelines/{pipeline_id}/files/{file_id}">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">delete</a>(file_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/pipelines/{pipeline_id}/files/{file_id}/status">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">get_status</a>(file_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_get_status_params.py">params</a>) -> <a href="./src/llama_cloud/types/managed_ingestion_status_response.py">ManagedIngestionStatusResponse</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/files/status-counts">client.pipelines.files.<a href="./src/llama_cloud/resources/pipelines/files.py">get_status_counts</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/file_get_status_counts_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/file_get_status_counts_response.py">FileGetStatusCountsResponse</a></code>

## Metadata

Types:

```python
from llama_cloud.types.pipelines import MetadataCreateResponse
```

Methods:

- <code title="put /api/v1/pipelines/{pipeline_id}/metadata">client.pipelines.metadata.<a href="./src/llama_cloud/resources/pipelines/metadata.py">create</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/metadata_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/metadata_create_response.py">MetadataCreateResponse</a></code>
- <code title="delete /api/v1/pipelines/{pipeline_id}/metadata">client.pipelines.metadata.<a href="./src/llama_cloud/resources/pipelines/metadata.py">delete_all</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/metadata_delete_all_params.py">params</a>) -> None</code>

## Documents

Types:

```python
from llama_cloud.types.pipelines import (
    CloudDocument,
    CloudDocumentCreate,
    TextNode,
    DocumentCreateResponse,
    DocumentGetChunksResponse,
    DocumentGetStatusCountsResponse,
    DocumentUpsertResponse,
)
```

Methods:

- <code title="post /api/v1/pipelines/{pipeline_id}/documents">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">create</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/document_create_response.py">DocumentCreateResponse</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/documents/paginated">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">list</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/cloud_document.py">SyncPaginatedCloudDocuments[CloudDocument]</a></code>
- <code title="delete /api/v1/pipelines/{pipeline_id}/documents/{document_id}">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">delete</a>(document_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/pipelines/{pipeline_id}/documents/{document_id}">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">get</a>(document_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/cloud_document.py">CloudDocument</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/documents/{document_id}/chunks">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">get_chunks</a>(document_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_get_chunks_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/document_get_chunks_response.py">DocumentGetChunksResponse</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/documents/{document_id}/status">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">get_status</a>(document_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_get_status_params.py">params</a>) -> <a href="./src/llama_cloud/types/managed_ingestion_status_response.py">ManagedIngestionStatusResponse</a></code>
- <code title="get /api/v1/pipelines/{pipeline_id}/documents/status-counts">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">get_status_counts</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_get_status_counts_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/document_get_status_counts_response.py">DocumentGetStatusCountsResponse</a></code>
- <code title="post /api/v1/pipelines/{pipeline_id}/documents/{document_id}/sync">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">sync</a>(document_id, \*, pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_sync_params.py">params</a>) -> object</code>
- <code title="put /api/v1/pipelines/{pipeline_id}/documents">client.pipelines.documents.<a href="./src/llama_cloud/resources/pipelines/documents.py">upsert</a>(pipeline_id, \*\*<a href="src/llama_cloud/types/pipelines/document_upsert_params.py">params</a>) -> <a href="./src/llama_cloud/types/pipelines/document_upsert_response.py">DocumentUpsertResponse</a></code>

# Retrievers

Types:

```python
from llama_cloud.types import (
    CompositeRetrievalMode,
    CompositeRetrievalResult,
    ReRankConfig,
    Retriever,
    RetrieverCreate,
    RetrieverPipeline,
    RetrieverListResponse,
)
```

Methods:

- <code title="post /api/v1/retrievers">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">create</a>(\*\*<a href="src/llama_cloud/types/retriever_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever.py">Retriever</a></code>
- <code title="put /api/v1/retrievers/{retriever_id}">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">update</a>(retriever_id, \*\*<a href="src/llama_cloud/types/retriever_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever.py">Retriever</a></code>
- <code title="get /api/v1/retrievers">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">list</a>(\*\*<a href="src/llama_cloud/types/retriever_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever_list_response.py">RetrieverListResponse</a></code>
- <code title="delete /api/v1/retrievers/{retriever_id}">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">delete</a>(retriever_id, \*\*<a href="src/llama_cloud/types/retriever_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/retrievers/{retriever_id}">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">get</a>(retriever_id, \*\*<a href="src/llama_cloud/types/retriever_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever.py">Retriever</a></code>
- <code title="get /api/v1/beta/retrievers">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">list_paginated</a>(\*\*<a href="src/llama_cloud/types/retriever_list_paginated_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever.py">SyncPaginatedCursor[Retriever]</a></code>
- <code title="post /api/v1/retrievers/retrieve">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">search</a>(\*\*<a href="src/llama_cloud/types/retriever_search_params.py">params</a>) -> <a href="./src/llama_cloud/types/composite_retrieval_result.py">CompositeRetrievalResult</a></code>
- <code title="put /api/v1/retrievers">client.retrievers.<a href="./src/llama_cloud/resources/retrievers/retrievers.py">upsert</a>(\*\*<a href="src/llama_cloud/types/retriever_upsert_params.py">params</a>) -> <a href="./src/llama_cloud/types/retriever.py">Retriever</a></code>

## Retriever

Methods:

- <code title="post /api/v1/retrievers/{retriever_id}/retrieve">client.retrievers.retriever.<a href="./src/llama_cloud/resources/retrievers/retriever.py">search</a>(retriever_id, \*\*<a href="src/llama_cloud/types/retrievers/retriever_search_params.py">params</a>) -> <a href="./src/llama_cloud/types/composite_retrieval_result.py">CompositeRetrievalResult</a></code>

# Indexes

Types:

```python
from llama_cloud.types import IndexCreateResponse, IndexListResponse, IndexGetResponse
```

Methods:

- <code title="post /api/v1/indexes">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">create</a>(\*\*<a href="src/llama_cloud/types/index_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/index_create_response.py">IndexCreateResponse</a></code>
- <code title="get /api/v1/indexes">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">list</a>(\*\*<a href="src/llama_cloud/types/index_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/index_list_response.py">SyncPaginatedCursor[IndexListResponse]</a></code>
- <code title="delete /api/v1/indexes/{index_id}">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">delete</a>(index_id, \*\*<a href="src/llama_cloud/types/index_delete_params.py">params</a>) -> None</code>
- <code title="post /api/v1/indexes/{index_id}/sync/cancel">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">cancel_sync</a>(index_id, \*\*<a href="src/llama_cloud/types/index_cancel_sync_params.py">params</a>) -> object</code>
- <code title="get /api/v1/indexes/{index_id}">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">get</a>(index_id, \*\*<a href="src/llama_cloud/types/index_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/index_get_response.py">IndexGetResponse</a></code>
- <code title="post /api/v1/indexes/{index_id}/sync">client.indexes.<a href="./src/llama_cloud/resources/indexes.py">sync</a>(index_id, \*\*<a href="src/llama_cloud/types/index_sync_params.py">params</a>) -> object</code>

# Retrieval

Types:

```python
from llama_cloud.types import (
    RetrievalRetrieveResponse,
    RetrievalFindResponse,
    RetrievalGrepResponse,
    RetrievalReadResponse,
)
```

Methods:

- <code title="post /api/v1/retrieval/retrieve">client.retrieval.<a href="./src/llama_cloud/resources/retrieval.py">retrieve</a>(\*\*<a href="src/llama_cloud/types/retrieval_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/retrieval_retrieve_response.py">RetrievalRetrieveResponse</a></code>
- <code title="post /api/v1/retrieval/files/find">client.retrieval.<a href="./src/llama_cloud/resources/retrieval.py">find</a>(\*\*<a href="src/llama_cloud/types/retrieval_find_params.py">params</a>) -> <a href="./src/llama_cloud/types/retrieval_find_response.py">SyncPaginatedCursorPost[RetrievalFindResponse]</a></code>
- <code title="post /api/v1/retrieval/files/grep">client.retrieval.<a href="./src/llama_cloud/resources/retrieval.py">grep</a>(\*\*<a href="src/llama_cloud/types/retrieval_grep_params.py">params</a>) -> <a href="./src/llama_cloud/types/retrieval_grep_response.py">SyncPaginatedCursorPost[RetrievalGrepResponse]</a></code>
- <code title="post /api/v1/retrieval/files/read">client.retrieval.<a href="./src/llama_cloud/resources/retrieval.py">read</a>(\*\*<a href="src/llama_cloud/types/retrieval_read_params.py">params</a>) -> <a href="./src/llama_cloud/types/retrieval_read_response.py">RetrievalReadResponse</a></code>

# Chat

Types:

```python
from llama_cloud.types import (
    ChatCreateResponse,
    ChatRetrieveResponse,
    ChatListResponse,
    ChatGetSummaryResponse,
)
```

Methods:

- <code title="post /api/v1/chat">client.chat.<a href="./src/llama_cloud/resources/chat.py">create</a>(\*\*<a href="src/llama_cloud/types/chat_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/chat_create_response.py">ChatCreateResponse</a></code>
- <code title="get /api/v1/chat/{session_id}">client.chat.<a href="./src/llama_cloud/resources/chat.py">retrieve</a>(session_id, \*\*<a href="src/llama_cloud/types/chat_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/chat_retrieve_response.py">ChatRetrieveResponse</a></code>
- <code title="get /api/v1/chat">client.chat.<a href="./src/llama_cloud/resources/chat.py">list</a>(\*\*<a href="src/llama_cloud/types/chat_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/chat_list_response.py">SyncPaginatedCursor[ChatListResponse]</a></code>
- <code title="delete /api/v1/chat/{session_id}">client.chat.<a href="./src/llama_cloud/resources/chat.py">delete</a>(session_id, \*\*<a href="src/llama_cloud/types/chat_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/chat/{session_id}/summary">client.chat.<a href="./src/llama_cloud/resources/chat.py">get_summary</a>(session_id, \*\*<a href="src/llama_cloud/types/chat_get_summary_params.py">params</a>) -> <a href="./src/llama_cloud/types/chat_get_summary_response.py">ChatGetSummaryResponse</a></code>
- <code title="post /api/v1/chat/{session_id}/messages/stream">client.chat.<a href="./src/llama_cloud/resources/chat.py">stream</a>(session_id, \*\*<a href="src/llama_cloud/types/chat_stream_params.py">params</a>) -> object</code>

# Beta

## Indexes

Types:

```python
from llama_cloud.types.beta import IndexCreateResponse, IndexListResponse, IndexGetResponse
```

Methods:

- <code title="post /api/v1/indexes">client.beta.indexes.<a href="./src/llama_cloud/resources/beta/indexes.py">create</a>(\*\*<a href="src/llama_cloud/types/beta/index_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/index_create_response.py">IndexCreateResponse</a></code>
- <code title="get /api/v1/indexes">client.beta.indexes.<a href="./src/llama_cloud/resources/beta/indexes.py">list</a>(\*\*<a href="src/llama_cloud/types/beta/index_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/index_list_response.py">SyncPaginatedCursor[IndexListResponse]</a></code>
- <code title="delete /api/v1/indexes/{index_id}">client.beta.indexes.<a href="./src/llama_cloud/resources/beta/indexes.py">delete</a>(index_id, \*\*<a href="src/llama_cloud/types/beta/index_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/indexes/{index_id}">client.beta.indexes.<a href="./src/llama_cloud/resources/beta/indexes.py">get</a>(index_id, \*\*<a href="src/llama_cloud/types/beta/index_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/index_get_response.py">IndexGetResponse</a></code>
- <code title="post /api/v1/indexes/{index_id}/sync">client.beta.indexes.<a href="./src/llama_cloud/resources/beta/indexes.py">sync</a>(index_id, \*\*<a href="src/llama_cloud/types/beta/index_sync_params.py">params</a>) -> object</code>

## Retrieval

Types:

```python
from llama_cloud.types.beta import (
    RetrievalRetrieveResponse,
    RetrievalFindResponse,
    RetrievalGrepResponse,
    RetrievalReadResponse,
)
```

Methods:

- <code title="post /api/v1/retrieval/retrieve">client.beta.retrieval.<a href="./src/llama_cloud/resources/beta/retrieval.py">retrieve</a>(\*\*<a href="src/llama_cloud/types/beta/retrieval_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/retrieval_retrieve_response.py">RetrievalRetrieveResponse</a></code>
- <code title="post /api/v1/retrieval/files/find">client.beta.retrieval.<a href="./src/llama_cloud/resources/beta/retrieval.py">find</a>(\*\*<a href="src/llama_cloud/types/beta/retrieval_find_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/retrieval_find_response.py">SyncPaginatedCursorPost[RetrievalFindResponse]</a></code>
- <code title="post /api/v1/retrieval/files/grep">client.beta.retrieval.<a href="./src/llama_cloud/resources/beta/retrieval.py">grep</a>(\*\*<a href="src/llama_cloud/types/beta/retrieval_grep_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/retrieval_grep_response.py">SyncPaginatedCursorPost[RetrievalGrepResponse]</a></code>
- <code title="post /api/v1/retrieval/files/read">client.beta.retrieval.<a href="./src/llama_cloud/resources/beta/retrieval.py">read</a>(\*\*<a href="src/llama_cloud/types/beta/retrieval_read_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/retrieval_read_response.py">RetrievalReadResponse</a></code>

## Chat

Types:

```python
from llama_cloud.types.beta import (
    ChatCreateResponse,
    ChatRetrieveResponse,
    ChatListResponse,
    ChatGetSummaryResponse,
)
```

Methods:

- <code title="post /api/v1/chat">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">create</a>(\*\*<a href="src/llama_cloud/types/beta/chat_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/chat_create_response.py">ChatCreateResponse</a></code>
- <code title="get /api/v1/chat/{session_id}">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">retrieve</a>(session_id, \*\*<a href="src/llama_cloud/types/beta/chat_retrieve_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/chat_retrieve_response.py">ChatRetrieveResponse</a></code>
- <code title="get /api/v1/chat">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">list</a>(\*\*<a href="src/llama_cloud/types/beta/chat_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/chat_list_response.py">SyncPaginatedCursor[ChatListResponse]</a></code>
- <code title="delete /api/v1/chat/{session_id}">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">delete</a>(session_id, \*\*<a href="src/llama_cloud/types/beta/chat_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/chat/{session_id}/summary">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">get_summary</a>(session_id, \*\*<a href="src/llama_cloud/types/beta/chat_get_summary_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/chat_get_summary_response.py">ChatGetSummaryResponse</a></code>
- <code title="post /api/v1/chat/{session_id}/messages/stream">client.beta.chat.<a href="./src/llama_cloud/resources/beta/chat.py">stream</a>(session_id, \*\*<a href="src/llama_cloud/types/beta/chat_stream_params.py">params</a>) -> object</code>

## Attachments

Types:

```python
from llama_cloud.types.beta import AttachmentListResponse
```

Methods:

- <code title="get /api/v1/beta/attachments">client.beta.attachments.<a href="./src/llama_cloud/resources/beta/attachments.py">list</a>(\*\*<a href="src/llama_cloud/types/beta/attachment_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/attachment_list_response.py">SyncPaginatedCursor[AttachmentListResponse]</a></code>
- <code title="get /api/v1/beta/attachments/{attachment_name}">client.beta.attachments.<a href="./src/llama_cloud/resources/beta/attachments.py">get</a>(attachment_name, \*\*<a href="src/llama_cloud/types/beta/attachment_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/presigned_url.py">PresignedURL</a></code>

## AgentData

Types:

```python
from llama_cloud.types.beta import (
    AgentData,
    AgentDataDeleteResponse,
    AgentDataAggregateResponse,
    AgentDataDeleteByQueryResponse,
)
```

Methods:

- <code title="post /api/v1/beta/agent-data">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">create</a>(\*\*<a href="src/llama_cloud/types/beta/agent_data_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data.py">AgentData</a></code>
- <code title="put /api/v1/beta/agent-data/{item_id}">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">update</a>(item_id, \*\*<a href="src/llama_cloud/types/beta/agent_data_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data.py">AgentData</a></code>
- <code title="delete /api/v1/beta/agent-data/{item_id}">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">delete</a>(item_id, \*\*<a href="src/llama_cloud/types/beta/agent_data_delete_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data_delete_response.py">AgentDataDeleteResponse</a></code>
- <code title="post /api/v1/beta/agent-data/:aggregate">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">aggregate</a>(\*\*<a href="src/llama_cloud/types/beta/agent_data_aggregate_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data_aggregate_response.py">SyncPaginatedCursorPost[AgentDataAggregateResponse]</a></code>
- <code title="post /api/v1/beta/agent-data/:delete">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">delete_by_query</a>(\*\*<a href="src/llama_cloud/types/beta/agent_data_delete_by_query_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data_delete_by_query_response.py">AgentDataDeleteByQueryResponse</a></code>
- <code title="get /api/v1/beta/agent-data/{item_id}">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">get</a>(item_id, \*\*<a href="src/llama_cloud/types/beta/agent_data_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data.py">AgentData</a></code>
- <code title="post /api/v1/beta/agent-data/:search">client.beta.agent_data.<a href="./src/llama_cloud/resources/beta/agent_data.py">search</a>(\*\*<a href="src/llama_cloud/types/beta/agent_data_search_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/agent_data.py">SyncPaginatedCursorPost[AgentData]</a></code>

## Directories

Types:

```python
from llama_cloud.types.beta import (
    DirectoryCreateResponse,
    DirectoryUpdateResponse,
    DirectoryListResponse,
    DirectoryGetResponse,
)
```

Methods:

- <code title="post /api/v1/beta/directories">client.beta.directories.<a href="./src/llama_cloud/resources/beta/directories/directories.py">create</a>(\*\*<a href="src/llama_cloud/types/beta/directory_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directory_create_response.py">DirectoryCreateResponse</a></code>
- <code title="patch /api/v1/beta/directories/{directory_id}">client.beta.directories.<a href="./src/llama_cloud/resources/beta/directories/directories.py">update</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directory_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directory_update_response.py">DirectoryUpdateResponse</a></code>
- <code title="get /api/v1/beta/directories">client.beta.directories.<a href="./src/llama_cloud/resources/beta/directories/directories.py">list</a>(\*\*<a href="src/llama_cloud/types/beta/directory_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directory_list_response.py">SyncPaginatedCursor[DirectoryListResponse]</a></code>
- <code title="delete /api/v1/beta/directories/{directory_id}">client.beta.directories.<a href="./src/llama_cloud/resources/beta/directories/directories.py">delete</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directory_delete_params.py">params</a>) -> None</code>
- <code title="get /api/v1/beta/directories/{directory_id}">client.beta.directories.<a href="./src/llama_cloud/resources/beta/directories/directories.py">get</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directory_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directory_get_response.py">DirectoryGetResponse</a></code>

### Files

Types:

```python
from llama_cloud.types.beta.directories import (
    FileUpdateResponse,
    FileListResponse,
    FileAddResponse,
    FileGetResponse,
    FileUploadResponse,
)
```

Methods:

- <code title="patch /api/v1/beta/directories/{directory_id}/files/{directory_file_id}">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">update</a>(directory_file_id, \*, directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_update_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directories/file_update_response.py">FileUpdateResponse</a></code>
- <code title="get /api/v1/beta/directories/{directory_id}/files">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">list</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directories/file_list_response.py">SyncPaginatedCursor[FileListResponse]</a></code>
- <code title="delete /api/v1/beta/directories/{directory_id}/files/{directory_file_id}">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">delete</a>(directory_file_id, \*, directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_delete_params.py">params</a>) -> None</code>
- <code title="post /api/v1/beta/directories/{directory_id}/files">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">add</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_add_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directories/file_add_response.py">FileAddResponse</a></code>
- <code title="get /api/v1/beta/directories/{directory_id}/files/{directory_file_id}">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">get</a>(directory_file_id, \*, directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directories/file_get_response.py">FileGetResponse</a></code>
- <code title="post /api/v1/beta/directories/{directory_id}/files/upload">client.beta.directories.files.<a href="./src/llama_cloud/resources/beta/directories/files.py">upload</a>(directory_id, \*\*<a href="src/llama_cloud/types/beta/directories/file_upload_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/directories/file_upload_response.py">FileUploadResponse</a></code>

## Split

Types:

```python
from llama_cloud.types.beta import (
    SplitCategory,
    SplitDocumentInput,
    SplitResultResponse,
    SplitSegmentResponse,
    SplitCreateResponse,
    SplitListResponse,
    SplitGetResponse,
)
```

Methods:

- <code title="post /api/v1/beta/split/jobs">client.beta.split.<a href="./src/llama_cloud/resources/beta/split.py">create</a>(\*\*<a href="src/llama_cloud/types/beta/split_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/split_create_response.py">SplitCreateResponse</a></code>
- <code title="get /api/v1/beta/split/jobs">client.beta.split.<a href="./src/llama_cloud/resources/beta/split.py">list</a>(\*\*<a href="src/llama_cloud/types/beta/split_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/split_list_response.py">SyncPaginatedCursor[SplitListResponse]</a></code>
- <code title="get /api/v1/beta/split/jobs/{split_job_id}">client.beta.split.<a href="./src/llama_cloud/resources/beta/split.py">get</a>(split_job_id, \*\*<a href="src/llama_cloud/types/beta/split_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/beta/split_get_response.py">SplitGetResponse</a></code>

# Alpha

## Verify

Types:

```python
from llama_cloud.types.alpha import (
    VerifyCreateResponse,
    VerifyListResponse,
    VerifyCancelResponse,
    VerifyGetResponse,
    VerifyGetDetailsResponse,
)
```

Methods:

- <code title="post /api/alpha/verify">client.alpha.verify.<a href="./src/llama_cloud/resources/alpha/verify.py">create</a>(\*\*<a href="src/llama_cloud/types/alpha/verify_create_params.py">params</a>) -> <a href="./src/llama_cloud/types/alpha/verify_create_response.py">VerifyCreateResponse</a></code>
- <code title="get /api/alpha/verify">client.alpha.verify.<a href="./src/llama_cloud/resources/alpha/verify.py">list</a>(\*\*<a href="src/llama_cloud/types/alpha/verify_list_params.py">params</a>) -> <a href="./src/llama_cloud/types/alpha/verify_list_response.py">SyncPaginatedCursor[VerifyListResponse]</a></code>
- <code title="post /api/alpha/verify/{job_id}/cancel">client.alpha.verify.<a href="./src/llama_cloud/resources/alpha/verify.py">cancel</a>(job_id, \*\*<a href="src/llama_cloud/types/alpha/verify_cancel_params.py">params</a>) -> <a href="./src/llama_cloud/types/alpha/verify_cancel_response.py">VerifyCancelResponse</a></code>
- <code title="get /api/alpha/verify/{job_id}">client.alpha.verify.<a href="./src/llama_cloud/resources/alpha/verify.py">get</a>(job_id, \*\*<a href="src/llama_cloud/types/alpha/verify_get_params.py">params</a>) -> <a href="./src/llama_cloud/types/alpha/verify_get_response.py">VerifyGetResponse</a></code>
- <code title="get /api/alpha/verify/{job_id}/details">client.alpha.verify.<a href="./src/llama_cloud/resources/alpha/verify.py">get_details</a>(job_id, \*\*<a href="src/llama_cloud/types/alpha/verify_get_details_params.py">params</a>) -> <a href="./src/llama_cloud/types/alpha/verify_get_details_response.py">VerifyGetDetailsResponse</a></code>
